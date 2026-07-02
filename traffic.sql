CREATE DATABASE IF NOT EXISTS traffic_management;

USE traffic_management;

CREATE TABLE IF NOT EXISTS traffic_logs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    image_name VARCHAR(255),
    vehicle_count INT,
    traffic_level VARCHAR(20),
    signal_time INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);