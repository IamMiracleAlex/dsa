	-- To use this file, replace `db_name`, `user_name` and `password` with the actual names
    -- you intend to use

    -- Enter postgres shell with `psql postgres`, And run the script with `\i path_to_file/file_name.sql` (Absolute path)
    -- e.g: \i ~/Desktop/sql.sql;
    -- Or  `\ir file_name.sql` (relative path from the place of excution)

    -- Or `psql -U username -d database_name -a -f file_name`

 
    
--     -- Create a database with db_name "
--     CREATE DATABASE mydb;

-- 	-- Create a user with chosen password
--     CREATE USER torilo_user WITH PASSWORD 'torilo_password';

-- 	-- Configure the user to suit django recommendations and make queries faster.
-- 	ALTER ROLE torilo_user SET client_encoding TO 'utf8';
-- 	ALTER ROLE torilo_user SET default_transaction_isolation TO 'read committed';
-- 	ALTER ROLE torilo_user SET timezone TO 'UTC';

-- 	-- Grant all privileges to the new user
-- 	GRANT ALL PRIVILEGES ON DATABASE mydb TO torilo_user;
	
-- -- Grant user permission to create db (helpful for test db)
-- 	ALTER USER torilo_user CREATEDB;  
