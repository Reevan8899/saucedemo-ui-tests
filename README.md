# Функциональные тесты SauceDemo

Пять UI-сценариев для учебного магазина SauceDemo. `pages/` содержит Page Object для входа и каталога, `tests/` содержит проверки авторизации и корзины. Фикстура в `conftest.py` создаёт отдельную сессию Chrome для каждого теста.

## Сценарии

| Сценарий | Ожидаемый результат |
| --- | --- |
| Вход стандартного пользователя | Открывается каталог товаров |
| Вход заблокированного пользователя | Форма сообщает о блокировке |
| Вход с неверным паролем | Форма сообщает о несовпадении данных |
| Добавление рюкзака | Счётчик корзины равен 1 |
| Удаление рюкзака | Счётчик исчезает, кнопка `Add to cart` доступна |

Используются публичные учебные аккаунты. Тесты работают на [SauceDemo](https://www.saucedemo.com/).

## Запуск в PowerShell

Нужны Python 3.10+, Java и Allure Report 2. Selenium Manager подбирает драйвер для установленного Chrome или загружает Chrome for Testing. [Документация Selenium Manager](https://www.selenium.dev/documentation/selenium_manager/) · [Установка Allure для Windows](https://allurereport.org/docs/v2/install-for-windows/)

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest tests/ -v --alluredir=allure-results --clean-alluredir
```

По умолчанию браузер запускается без окна. Опция `--headed` включает видимое окно Chrome.

## Параллельный прогон и отчёт

```powershell
.\.venv\Scripts\python.exe -m pytest tests/ -vv -n 3 --alluredir=allure-results --clean-alluredir
allure generate allure-results --clean --single-file -o allure-report
```

`allure-report/index.html` открывает интерактивный отчёт. В разделе Behaviors результаты сгруппированы по авторизации и корзине. В карточке теста доступны шаги и вложения. Команда `allure serve allure-results` открывает отчёт через временный локальный сервер.
