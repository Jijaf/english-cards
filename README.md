# Карточки: английский

Веб-приложение (PWA) с карточками английских слов: свайпы, озвучка, колоды-папки, импорт/экспорт JSON и синхронизация прогресса через Google Drive (`drive.appdata`).

## Публикация на GitHub Pages
1. Загрузите все файлы из этой папки в корень репозитория.
2. Settings → Pages → Deploy from a branch → `main` / `(root)`.
3. Адрес: `https://<логин>.github.io/<репозиторий>/`.

## Google-вход
В Google Cloud Console → Credentials → ваш OAuth Client ID → **Authorized JavaScript origins** добавьте `https://<логин>.github.io` (без пути и слэша в конце).

## Обновление версии
После изменения `index.html` увеличьте `CACHE` в `sw.js` (например, `cards-v15.5.1`), иначе устройства покажут старую версию.

## Аудио-пак (необязательно)
Положите mp3 в папку `audio/` и укажите `./audio/` в настройках приложения.
