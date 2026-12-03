
-- Create consolidated final member table

DROP TABLE IF EXISTS final_member;

CREATE TABLE final_member AS

SELECT * FROM member_usa

UNION ALL

SELECT * FROM member_au

UNION ALL

SELECT * FROM member_ind;

-- Verify final records

SELECT COUNT(*) AS total_records
FROM final_member;

-- Display final data

SELECT *
FROM final_member
ORDER BY member_id, country;
