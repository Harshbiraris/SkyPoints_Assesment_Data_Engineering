
-- 1. Create USA members table
CREATE TABLE IF NOT EXISTS member_usa AS
SELECT *
FROM stg_member
WHERE country = 'USA';

-- 2. Create Australia members table
CREATE TABLE IF NOT EXISTS member_au AS
SELECT *
FROM stg_member
WHERE country = 'AU';

-- 3. Create India members table
CREATE TABLE IF NOT EXISTS member_ind
AS
SELECT *
FROM stg_member
WHERE country = 'IND';
