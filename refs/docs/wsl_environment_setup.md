# WSL 기반 dbt 교육 환경 설정 가이드

이 문서는 WSL(Windows Subsystem for Linux) 환경에서 dbt 교육 프로젝트(`edu`)를 설정하기 위한 단계별 가이드입니다. 각 단계를 따라 필요한 도구를 설치하고 프로젝트 환경을 구성하십시오.

## 1. Python 3.12 설치

WSL 환경에서 Python 3.12를 설치합니다. Ubuntu/Debian 기반 WSL 배포판을 사용하는 경우 다음 명령어를 실행합니다.

```bash
sudo apt update
sudo apt install software-properties-common -y
sudo add-apt-repository ppa:deadsnakes/ppa -y
sudo apt update
sudo apt install python3.12 python3.12-venv python3.12-dev -y
sudo update-alternatives --install /usr/bin/python3 python3 /usr/bin/python3.12 1
sudo update-alternatives --config python3
```
설치 후 Python 버전을 확인합니다.
```bash
python3 --version
```

## 2. 가상 환경 (venv) 설정

프로젝트 종속성을 격리하기 위해 Python 가상 환경을 설정합니다.

1.  프로젝트 디렉토리로 이동합니다. (예시: `cd ~/projects/edu`)
2.  가상 환경을 생성합니다.
    ```bash
    python3 -m venv .venv
    ```
3.  가상 환경을 활성화합니다.
    ```bash
    source .venv/bin/activate
    ```
    (프롬프트가 `(.venv)`로 시작하는지 확인하여 활성화되었는지 확인합니다.)

## 3. `requirements.txt`를 통한 패키지 설치

활성화된 가상 환경 내에서 필요한 Python 패키지들을 설치합니다.

1.  프로젝트 루트 디렉토리로 이동하여 `refs/requirements.txt` 파일이 있는지 확인합니다.
2.  패키지를 설치합니다.
    ```bash
    pip install -r refs/requirements.txt
    ```

## 4. `dbconf.json.template` 파일 환경에 맞게 수정

`dbconf.json.template` 파일을 현재 환경에 맞게 수정하여 `dbconf.json`으로 저장합니다. 이 파일은 데이터베이스 연결 정보를 포함하고 있습니다.

1.  `refs/edu/dbconf.json.template` 파일을 엽니다.
2.  데이터베이스 연결 정보(호스트, 포트, 사용자, 비밀번호 등)를 실제 환경에 맞게 수정합니다.
3.  수정된 내용을 `dbconf.json` 파일로 저장합니다. (예: `cp refs/edu/dbconf.json.template refs/edu/dbconf.json` 후 `refs/edu/dbconf.json` 파일 수정)

## 5. `edu` 스키마 테이블 생성 및 데이터 입력 스크립트 실행

프로젝트에서 사용할 `edu` 스키마 및 초기 원본 테이블들을 생성하고 샘플 데이터를 로드합니다. 이 단계는 `refs/ddls`의 DDL 파일을 기반으로 테이블을 생성하고, `refs/datas`의 CSV 파일로부터 데이터를 로드합니다.

1.  프로젝트 루트 디렉토리로 이동합니다.
2.  데이터베이스 스키마를 초기화합니다. (`edu`, `stg`, `marts` 스키마를 삭제하고 새로 생성합니다.)
    ```bash
    python3 tools/manage_schemas_for_test.py
    ```
3.  모든 원본 테이블 DDL을 실행하여 테이블을 생성합니다.
    ```bash
    python3 tools/execute_all_ddls.py
    ```
4.  `edu` 스키마에 필요한 데이터를 로드합니다.
    ```bash
    python3 tools/load_data_from_csv.py
    ```

## 6. `stg`, `marts` 테이블 DDL 생성

dbt 모델 실행 전에 `stg` 및 `marts` 스키마에 필요한 테이블들을 DDL을 통해 미리 생성합니다. 이 과정은 `refs/ddls`에 있는 DDL 파일을 참조합니다.

1.  프로젝트 루트 디렉토리로 이동합니다.
2.  `stg` 및 `marts` 스키마를 포함한 모든 원본 테이블 DDL을 실행하여 테이블을 생성합니다.
    ```bash
    python3 tools/execute_all_ddls.py
    ```

## 7. dbt 환경설정 및 모델 실행 (교육에서 진행)

dbt의 `profiles.yml` 설정과 같은 환경설정, 그리고 `stg` 및 `marts` 모델의 실제 dbt 실행은 교육 세션 중에 다룰 예정입니다. 이 문서에는 포함되지 않습니다. 교육 과정에서 강사의 지침에 따라 설정을 완료하고 모델을 실행하십시오.
