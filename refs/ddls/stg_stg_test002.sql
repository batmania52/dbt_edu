CREATE TABLE stg.stg_test002 (
    id integer,
    name character varying(100),
    reg_dttm timestamp without time zone
);

COMMENT ON TABLE stg.stg_test002 IS 'test002 데이터의 스테이징 모델';
COMMENT ON COLUMN stg.stg_test002.id IS 'test002의 기본 키';
COMMENT ON COLUMN stg.stg_test002.name IS 'test002의 이름';
COMMENT ON COLUMN stg.stg_test002.reg_dttm IS 'test002의 등록 타임스탬프';
