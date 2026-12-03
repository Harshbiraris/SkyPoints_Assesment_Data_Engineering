
-- 1. Total records
SELECT COUNT(*) AS total_records
FROM final_member;

-- 2. Check duplicate member records
SELECT member_id, country, COUNT(*) AS duplicate_count
FROM final_member
GROUP BY member_id, country
HAVING COUNT(*) > 1;

-- 3. Check missing member names
SELECT *
FROM final_member
WHERE member_name IS NULL
   OR TRIM(member_name) = '';

-- 4. Check invalid flight dates
SELECT *
FROM final_member
WHERE flight_date < enrollment_date;

-- 5. Country-wise record count
SELECT country, COUNT(*) AS total_members
FROM final_member
GROUP BY country
ORDER BY country;

-- 6. Check missing enrollment dates
SELECT *
FROM final_member
WHERE enrollment_date IS NULL;
