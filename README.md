# Одночлены — Android-приложение для 7 класса

## Как получить APK через GitHub Actions

1. Создай пустой GitHub-репозиторий.
2. Загрузи **всё содержимое** этой папки в корень репозитория (включая `.github`).
3. Открой вкладку **Actions**.
4. Выбери workflow **Build Android APK** и нажми **Run workflow** (или дождись сборки после push).
5. Открой завершившийся запуск и скачай артефакт `odnochleny-debug-apk`.
6. Распакуй ZIP и установи APK на Android. При необходимости разреши установку приложений из этого источника.

## Локальный запуск на компьютере

Установи Python и Kivy:
```bash
python -m pip install kivy
python main.py
```

## Состав

- `main.py` — исходный код приложения.
- `buildozer.spec` — настройки Android-сборки.
- `.github/workflows/build-apk.yml` — автоматическая сборка APK на GitHub Actions.

Это debug APK для тестирования, не подписанный релиз для Google Play.
