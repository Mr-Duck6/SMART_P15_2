# IoT CI/CD Testing Framework

Практична робота 15.2 — CI/CD Pipeline для IoT, варіант 2: Testing Framework.

## 1. Призначення

Проєкт демонструє комплексне тестування IoT-системи моніторингу фармацевтичного складу з холодильною камерою. Фізичні пристрої не потрібні: сенсори, двері, живлення та часові події моделюються програмно.

Реалізовано:
- unit-тести правил температури, дверей та живлення;
- mock Items/states через pytest fixtures;
- integration та end-to-end сценарії;
- simulation-based тести датчиків, подій, часу та відмов;
- performance, load та stress перевірки;
- звіти покриття у форматах HTML та XML;
- CI у GitHub Actions; додатково наведено GitLab CI;
- базові OpenHAB Items та Sitemap для демонстрації UI.

## 2. Архітектура тестування

| Рівень | Розташування | Що перевіряється |
|---|---|---|
| Unit | `tests/unit/` | Окремі правила та граничні значення |
| Integration | `tests/integration/` | Взаємодія правил, журнал порушень, відновлення |
| Simulation | `tests/simulation/` | Віртуальні пристрої, часові події, відмови |
| Performance | `tests/performance/` | Час реакції, навантаження, пам'ять |

Основна логіка знаходиться у `src/iot_framework/engine.py`. Симулятор подій — `simulator.py`. Тестовий runner — `test_runner.py`.

## 3. Каталог тестових сценаріїв

### Unit tests
- температура в межах +2...+8 °C не викликає тривогу;
- температура нижче +2 °C або вище +8 °C понад 5 хвилин створює порушення;
- рівно +2 °C та +8 °C є допустимими межами;
- відновлення температури скидає таймер;
- двері відкриті понад 2 хвилини — попередження;
- двері відкриті понад 5 хвилин — тривога;
- закриття дверей скидає таймер;
- втрата живлення створює повідомлення «Не відчиняти камери»;
- тривалість відключення живлення вимірюється.

### Integration tests
- одночасне виникнення температурного порушення, відкритих дверей і втрати живлення;
- перевірка запису температурного порушення до журналу;
- відновлення після повернення живлення.

### Simulation tests
- симуляція перегріву;
- відкриття та закриття дверей;
- симуляція зникнення живлення;
- перевірка некоректної події симулятора.

### Performance tests
- 10 000 обчислень правил із вимірюванням часу;
- 5 000 циклів перемикання живлення;
- перевірка використання пам'яті процесом.

## 4. Встановлення та запуск локально

Потрібні Python 3.12+, Git та VS Code.

### Windows PowerShell

```powershell
# 1. Створити та активувати віртуальне середовище
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2. Встановити залежності
python -m pip install --upgrade pip
pip install -r requirements.txt

# 3. Запустити повний набір тестів та coverage
python test_runner.py
```

Якщо PowerShell блокує активацію середовища:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

Альтернатива без активації:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe test_runner.py
```

### Окремі категорії

```powershell
pytest -m unit -v
pytest -m integration -v
pytest -m simulation -v
pytest -m performance -v
```

### Звіт покриття

Після `python test_runner.py` відкрийте:

- `reports/coverage/index.html` — інтерактивний HTML-звіт;
- `reports/coverage.xml` — XML для CI/Codecov.

Альтернативний запуск:

```powershell
pytest --cov=iot_framework --cov-report=term-missing --cov-report=html
```

## 5. Docker та OpenHAB

Тестовий набір не залежить від запущеного OpenHAB або MQTT — його можна виконати повністю локально. Docker Compose надає додаткове середовище для демонстрації інтеграції.

Запуск:

```powershell
docker compose up -d
docker compose ps
```

OpenHAB UI: http://localhost:8080

Перший запуск OpenHAB може тривати кілька хвилин. Після перевірки:

```powershell
docker compose logs -f openhab
docker compose down
```

Для видалення також іменованих томів (увага: буде видалено дані OpenHAB):

```powershell
docker compose down -v
```

MQTT broker доступний на `localhost:1883`. У цій навчальній конфігурації анонімний доступ увімкнено лише для локального тестового середовища.

## 6. GitHub Actions CI

1. Створіть GitHub repository.
2. Додайте всі файли проєкту та виконайте push у `main`.
3. Відкрийте вкладку **Actions**.
4. Workflow `IoT Testing Framework CI` автоматично встановить Python, залежності, запустить тести та сформує coverage.
5. Артефакт `coverage-report` можна завантажити зі сторінки запуску workflow.

Команди Git:

```powershell
git init
git add .
git commit -m "Initial IoT testing framework"
git branch -M main
git remote add origin https://github.com/USERNAME/REPOSITORY.git
git push -u origin main
```

Замініть URL на адресу власного GitHub repository.

## 7. Codecov

Workflow створює `reports/coverage.xml` і передає його до Codecov. Для публічного репозиторію можна підключити його на https://app.codecov.io/. Для приватного репозиторію додайте секрет `CODECOV_TOKEN` у GitHub: Settings → Secrets and variables → Actions. Потім за потреби додайте `token: ${{ secrets.CODECOV_TOKEN }}` до кроку Codecov у `.github/workflows/ci.yml`.

## 8. GitLab CI

Файл `.gitlab-ci.yml` містить альтернативний pipeline. Якщо використовується GitLab, імпортуйте репозиторій і запустіть pipeline у вкладці **Build → Pipelines**. Для одного репозиторію достатньо використовувати одну CI платформу — GitHub Actions або GitLab CI.

## 9. Структура репозиторію

```text
iot-cicd-testing-framework/
├── .github/
│   └── workflows/
│       └── ci.yml
├── mosquitto/
│   └── mosquitto.conf
├── openhab/
│   └── conf/
│       ├── items/
│       │   └── iot.items
│       └── sitemaps/
│           └── iot.sitemap
├── src/
│   └── iot_framework/
│       ├── __init__.py
│       ├── engine.py
│       └── simulator.py
├── tests/
│   ├── conftest.py
│   ├── unit/
│   │   ├── test_temperature_rules.py
│   │   └── test_door_power_rules.py
│   ├── integration/
│   │   └── test_multi_rule_scenarios.py
│   ├── simulation/
│   │   └── test_device_simulation.py
│   └── performance/
│       └── test_performance.py
├── .gitignore
├── .gitlab-ci.yml
├── docker-compose.yml
├── pytest.ini
├── requirements.txt
├── requirements-dev.txt
├── test_runner.py
└── README.md
```

## 10. Примітки щодо меж демонстрації

Це автономний навчальний testing framework: тести перевіряють Python-модель логіки IoT-правил, а OpenHAB конфігурація демонструє структуру Items та Sitemap. Поточний pipeline не виконує автоматичне керування OpenHAB через REST API і не перевіряє реальні MQTT-повідомлення брокера. Це можна додати як окремий розширений рівень інтеграційного тестування.
