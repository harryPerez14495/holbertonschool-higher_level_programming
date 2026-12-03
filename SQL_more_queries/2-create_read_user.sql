-- Create the database for the read-only user.
CREATE DATABASE IF NOT EXISTS hbtn_0d_2;
-- Create the local user with the required password.
CREATE USER IF NOT EXISTS 'user_0d_2'@'localhost' IDENTIFIED BY 'user_0d_2_pwd';
-- Allow the user to read all tables in this database.
GRANT SELECT ON hbtn_0d_2.* TO 'user_0d_2'@'localhost';
