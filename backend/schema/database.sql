create database fws;



\c fws;




create table admin(
   id SERIAL PRIMARY KEY,
    name varchar(100),
    email varchar(100),
    password varchar(100),
    created_at varchar(100),
    updated_at varchar(100)
);

create table tenants(
    id  SERIAL PRIMARY KEY,
    name varchar(100),
    email varchar(100),
    password varchar(100),
    created_at varchar(100),
    updated_at varchar(100)
);
CREATE TABLE domains (
    id SERIAL PRIMARY KEY,
    tenant_id INTEGER NOT NULL REFERENCES tenants(id) ON DELETE CASCADE,
    name VARCHAR(100) NOT NULL,
    tld VARCHAR(24),
    status VARCHAR(24) NOT NULL DEFAULT 'pending',
    rsp_uniq_id BIGINT,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    expires_at TIMESTAMPTZ,
    CONSTRAINT uq_domains_tenant_name UNIQUE (tenant_id, name)
);

CREATE INDEX idx_domains_expires_at ON domains (expires_at);