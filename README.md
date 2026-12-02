# IoT CI/CD Testing Framewor

## Призначення

Реалізовано:
- unit-тести правил температури, дверей та живлення;
- mock Items/states через pytest fixtures;
- integration та end-to-end сценарії;
- simulation-based тести датчиків, подій, часу та відмов;
- performance, load та stress перевірки;
- звіти покриття у форматах HTML та XML;
- CI у GitHub Actions; додатково наведено GitLab CI;
- базові OpenHAB Items та Sitemap для демонстрації UI.

## Архітектура тестування

| Рівень | Розташування | Що перевіряється |
|---|---|---|
| Unit | `tests/unit/` | Окремі правила та граничні значення |
| Integration | `tests/integration/` | Взаємодія правил, журнал порушень, відновлення |
| Simulation | `tests/simulation/` | Віртуальні пристрої, часові події, відмови |
| Performance | `tests/performance/` | Час реакції, навантаження, пам'ять |

## Каталог тестових сценаріїв

### Unit tests
- температура в межах +2...+8 °C не викликає тривогу;
- температура нижче +2 °C або вище +8 °C понад 5 хвилин створює порушення;
- рівно +2 °C та +8 °C є допустимими межами;
- відновлення температури скидає таймер;
- двері відкриті понад 2 хвилини - попередження;
- двері відкриті понад 5 хвилин - тривога;
- закриття дверей скидає таймер;
- втрата живлення створює повідомлення "Не відчиняти камери";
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

## Встановлення та запуск локально
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1

python -m pip install --upgrade pip
pip install -r requirements.txt

python test_runner.py


### Звіт покриття

Після python test_runner.py:
- `reports/coverage/index.html` інтерактивний HTML-звіт;
- `reports/coverage.xml` XML для CI/Codecov.


## Docker та OpenHAB
Тестовий набір не залежить від запущеного OpenHAB або MQTT - його можна виконати повністю локально. Docker Compose надає додаткове середовище для демонстрації інтеграції.

Запуск:
docker compose up -d
docker compose ps
OpenHAB UI: http://localhost:8080

## GitHub Actions CI
1. Створити GitHub repository.
2. Додати всі файли проєкту та виконавиконати push у main.
3. Відкрити Actions.
5. Артефакт coverage-report можна завантажити зі сторінки запуску workflow.


## Codecov
Workflow створює reports/coverage.xml і передає його до Codecov. Для публічного репозиторію можна підключити його на https://app.codecov.io/. Для приватного репозиторію додайте секрет CODECOV_TOKEN у GitHub: Settings -> Secrets and variables -> Actions.

## GitLab CI
Файл .gitlab-ci.yml містить альтернативний pipeline. Якщо використовується GitLab, імпортуйте репозиторій і запустіть pipeline у вкладці Build -> Pipelines. Для одного репозиторію достатньо використовувати одну CI платформу — GitHub Actions або GitLab CI.

## Структура репозиторію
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

## ШІ
ШІ під час виконання завдання не використовувався. 
