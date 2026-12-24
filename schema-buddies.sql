CREATE TABLE IF NOT EXISTS conf (k TEXT PRIMARY KEY, v TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS buds (id TEXT PRIMARY KEY, a TEXT NOT NULL, b TEXT NOT NULL, t INTEGER, treat TEXT, day TEXT);
CREATE INDEX IF NOT EXISTS buds_a ON buds (a);
CREATE INDEX IF NOT EXISTS buds_b ON buds (b);
CREATE TABLE IF NOT EXISTS bud_state (uid TEXT PRIMARY KEY, name TEXT, g TEXT, prom TEXT, brk INTEGER DEFAULT 0, t INTEGER, x TEXT, fit TEXT);
CREATE TABLE IF NOT EXISTS bud_code (code TEXT PRIMARY KEY, uid TEXT NOT NULL, exp INTEGER, used INTEGER DEFAULT 0);
CREATE TABLE IF NOT EXISTS bud_try (uid TEXT, t INTEGER);
CREATE TABLE IF NOT EXISTS bud_days (pair TEXT, day TEXT, a INTEGER DEFAULT 0, b INTEGER DEFAULT 0, PRIMARY KEY (pair, day));
CREATE TABLE IF NOT EXISTS bud_msg (id TEXT PRIMARY KEY, uid TEXT, frm TEXT, k TEXT, t INTEGER, pair TEXT, seen INTEGER DEFAULT 0, x TEXT);
CREATE INDEX IF NOT EXISTS bud_msg_u ON bud_msg (uid, seen);
CREATE TABLE IF NOT EXISTS bud_sos (id TEXT PRIMARY KEY, uid TEXT, t INTEGER, who TEXT, t0 INTEGER, done INTEGER DEFAULT 0);
CREATE INDEX IF NOT EXISTS bud_sos_u ON bud_sos (uid, t);
CREATE TABLE IF NOT EXISTS bud_wit (pair TEXT, whose TEXT, d TEXT, w INTEGER, h INTEGER, t INTEGER, PRIMARY KEY (pair, whose));
CREATE TABLE IF NOT EXISTS push (url TEXT PRIMARY KEY, uid TEXT, p TEXT, a TEXT, lang TEXT, t INTEGER);
CREATE INDEX IF NOT EXISTS push_u ON push (uid);
-- uid blocked who (both ways); uid '*' = removed from quit buddies by the team
CREATE TABLE IF NOT EXISTS bud_block (uid TEXT NOT NULL, who TEXT NOT NULL, t INTEGER, PRIMARY KEY (uid, who));
-- free Nimbo Plus for friends: one code, one person, for life. uid 'gone' = that person deleted everything
CREATE TABLE IF NOT EXISTS gift (code TEXT PRIMARY KEY, note TEXT, t INTEGER, uid TEXT, used INTEGER);
CREATE INDEX IF NOT EXISTS gift_u ON gift (uid);
