# Corridas en servidor (experimento definitivo)

Guía para lanzar las corridas en el servidor de la universidad desde una sesión SSH.
Todo funciona **sin sudo** y respeta a los otros usuarios (nice 19 + 8 hilos + gate de carga).

---

## 0. Qué se corre

| Experimento | XML | Runs por invocación | Invocaciones | Total |
|---|---|---|---|---|
| strategic per-step 50k | `strategic_50k_perstep.xml` | 80 | 6 | 480 (N=30), ~5,2 GB |
| random final 50k | `random_50k_final.xml` | 160 | 3 | 480 (N=30) |
| income-level final 50k | `income_50k_final.xml` | 80 | 3 | 240 (N=15) |
| controles per-step 50k | `controles_50k_perstep.xml` | 32 | 5 | 160 (N=5) |
| conflictivos 100k | `conflictivos_100k.xml` | 50 | 6 | 300 (N=30) |

**Total: 1.660 runs.** Estrategia: per-step solo para strategic (y controles reducidos);
random e income-level solo valor final.

---

## 1. Primer contacto con el servidor

```bash
ssh usuario@servidor
nproc; free -h; df -h ~; quota -s 2>/dev/null; uptime
```

Anota núcleos y **espacio libre**: se necesitan ~15 GB en el HOME (o en el disco local).

## 2. Clonar el repo y preparar git

```bash
git clone git@github.com:MateoTaito/tesis.git
cd tesis
git config user.name  "MateoTaito"
git config user.email "mtaito@alumnos.uai.cl"
git checkout -b server_exp_runs
```

Si el servidor no tiene clave SSH para GitHub, usa HTTPS con token:
`git clone https://<TOKEN>@github.com/MateoTaito/tesis.git`

## 3. Verificar entorno

```bash
bash server_runs/check_env.sh
```

Debe mostrar núcleos, RAM, disco, y el estado de java/netlogo/python.

## 4. Instalar lo que falte (sin sudo)

```bash
bash server_runs/setup_servidor.sh
bash server_runs/check_env.sh     # confirmar
```

Instala Java portátil (Temurin 17), NetLogo 6.4.0 y el venv Python si faltan.

## 5. Prueba de humo

```bash
bash server_runs/smoke_test.sh
```

Corre 2 runs × 200 ticks, valida el pipeline (netlogo → merge → slim → status → commit → push)
y verifica que el push funciona. **No sigas si esto falla.**

## 6. Sesión persistente

```bash
tmux new -s tesis
# dentro de tmux:
bash server_runs/supervisor.sh
# salir sin matar: Ctrl-B luego D
```

## 7. Red de seguridad tras corte de luz (opcional pero recomendado)

```bash
crontab -e
```
Añadir:
```
@reboot cd $HOME/tesis && bash server_runs/supervisor.sh >> server_runs/logs/cron.log 2>&1
```
El supervisor es idempotente: retoma contando lo ya escrito y no repite.

## 8. Monitoreo desde GitHub

- `server_runs/STATUS.md` se actualiza tras cada tanda.
- `git log origin/server_exp_runs --oneline -5` desde tu notebook.
- Al final aparece `DONE` en `STATUS.md`.

## 9. Al terminar

Abrir PR de `server_exp_runs` → `main` desde la web de GitHub.
Los CSV crudos NO se versionan: quedan en `server_runs/data/raw/`.
Antes de apagar, respáldalos:

```bash
tar czf ~/respaldo_raw_$(date +%F).tgz server_runs/data/raw
```

---

## Solución de problemas

| Síntoma | Causa probable | Acción |
|---|---|---|
| `netlogo-headless.sh: java: not found` | Sin Java | `bash server_runs/setup_servidor.sh` |
| `flock` dice que ya hay instancia | Supervisor previo vivo | `ps aux \| grep supervisor` |
| Push falla con 403 | Token/SSH | Reautenticar y `git push` |
| Load alto | Otros usuarios | El gate espera; ajusta `MAX_LOAD_FRACTION` |
| Disco lleno | Raw acumulado | Comprimir/borrar tandas viejas o mover a /var/tmp |

## Variables de entorno útiles

```bash
THREADS=6 MAX_LOAD_FRACTION=0.5 bash server_runs/supervisor.sh

# correr solo un subconjunto (una linea por experimento: tag|xml|target|inc)
cat > /tmp/plan.txt <<'PLAN'
strategic_50k|strategic_50k_perstep|30|5
PLAN
SUPERVISOR_PLAN=/tmp/plan.txt bash server_runs/supervisor.sh

# ensayo sin commit ni push
DRY_RUN=1 bash server_runs/supervisor.sh --selftest
```
