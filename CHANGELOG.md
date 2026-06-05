# Changelog

## v1.1.0 (2026-06-05)

### Added
- Dark mode support: `theme_preference` column in `members` table
- `GET /api/auth/theme` — ดูค่า theme ปัจจุบัน (light/dark)
- `PUT /api/auth/theme` — อัปเดตค่า theme (light/dark)
- `theme_preference` field ใน `/api/auth/me` response
- Pydantic validator สำหรับ `ThemeUpdate` schema
