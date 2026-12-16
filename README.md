# Shetel Travel

Сайт турагентства Shetel Travel, https://shetel-travel-kz.web.app (Firebase Hosting).

Исходники React-проекта были утеряны, поэтому репозиторий восстановлен из опубликованной сборки: в `public/` лежит готовый сайт как есть.

- `public/` — сайт, который уходит на хостинг.
- `src/tours.json` — данные новых туров (Китай + Гонконг, Азербайджан и Грузия). После правки: `cd src && python3 build.py`.
- `scripts/mirror.py` — скачивает текущий сайт с хостинга в `public/` (запускается workflow «Restore site»).
- Деплой: `firebase deploy --only hosting` или автоматически при пуше, если в секретах репозитория есть `FIREBASE_SERVICE_ACCOUNT`.
