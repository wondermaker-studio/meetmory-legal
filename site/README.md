# Meetmory 홍보 페이지

`https://meetmory.wondermaker.studio`에 올라가는 한 장짜리 소개 페이지입니다.

- `public/index.html`: 페이지 (한국어 / English 전환)
- `public/og.png`: 링크 미리보기 이미지
- `wrangler.jsonc`: Cloudflare 배포 설정

## 배포

이 `site` 폴더에서 실행합니다. 처음 한 번은 Cloudflare 로그인 창이 뜹니다.

```
npx wrangler deploy
```

개인정보처리방침과 명함 중계 페이지(`open.html`)는 지금처럼 GitHub Pages 주소에 그대로 둡니다.
