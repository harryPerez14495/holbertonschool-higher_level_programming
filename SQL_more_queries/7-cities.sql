-- Create the database for US states and cities.
CREATE DATABASE IF NOT EXISTS hbtn_0d_usa;

-- Select the database that contains the states table.
USE hbtn_0d_usa;

-- Create the cities table and link each city to its state.
CREATE TABLE IF NOT EXISTS cities (
    id INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    state_id INT NOT NULL,
    name VARCHAR(256) NOT NULL,
    FOREIGN KEY (state_id) REFERENCES states(id)
);
