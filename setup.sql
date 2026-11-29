-- Run only in a dedicated disposable lab database.
CREATE TABLE IF NOT EXISTS accounts (
 account_id integer PRIMARY KEY,
 balance integer NOT NULL CHECK (balance >= 0),
 version integer NOT NULL DEFAULT 0
);
INSERT INTO accounts(account_id,balance) VALUES (1,1000),(2,1000)
ON CONFLICT (account_id) DO NOTHING;
