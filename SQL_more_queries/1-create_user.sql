-- Create the local MySQL user if it does not already exist.
CREATE USER IF NOT EXISTS 'user_0d_1'@'localhost' IDENTIFIED BY 'user_0d_1_pwd';
-- Grant the user all privileges on all databases and tables.
GRANT ALL PRIVILEGES ON *.* TO 'user_0d_1'@'localhost';
