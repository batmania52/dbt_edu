CREATE TABLE stg.stg_test001 (
    id integer,
    name character varying(100),
    created_at timestamp without time zone
);

COMMENT ON TABLE stg.stg_test001 IS 'test001 데이터의 스테이징 모델';
COMMENT ON COLUMN stg.stg_test001.id IS 'test001의 기본 키';
COMMENT ON COLUMN stg.stg_test001.name IS 'test001의 이름';
COMMENT ON COLUMN stg.stg_test001.created_at IS 'test001의 생성 타임스탬프';
