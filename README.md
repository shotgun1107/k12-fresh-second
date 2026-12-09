# fresh-second

K12 P2 기본 배포 경로 확인용 정적 사이트. Python 표준 라이브러리만 쓰고 DB, 비밀값, 외부 접속, 쓰기 저장소가 없다. 빌드에는 `static` 프로필과 설치판의 고정 Python 이미지를 사용한다.

- `GET /`: 정적 HTML
- `GET /healthz`: `{"ok":true}`
- `GET /version`: `{"version":"<K12_COMMIT의 전체 40자리 SHA>"}`

개발 VM 저장소 루트에서 `python3 -B test_site.py`로 응답 계약을 확인한다(리스너를 띄우지 않음). 앱은 배포 VM에서 플랫폼이 주입한 `K12_COMMIT`으로 `0.0.0.0:8080`에 기동한다. 등록의 주소 선언은 공개 승인이 아니다. 운영 순서는 K12 문서의 `k12-tracks/p2/build/SECOND_SERVICE_RUN.md`를 따른다.
