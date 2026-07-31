-- =========================================================
-- PROPERTY RENTAL MANAGEMENT SYSTEM DATABASE
-- File : DATABASE/property_rental.sql
-- =========================================================

DROP DATABASE IF EXISTS property_rental_system;
CREATE DATABASE property_rental_system;

USE property_rental_system;

-- =========================================================
-- ADMIN TABLE
-- =========================================================

CREATE TABLE admin
(
    admin_id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    password VARCHAR(100) NOT NULL,
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(100),
    phone VARCHAR(20)
);

-- =========================================================
-- OWNER TABLE
-- =========================================================

CREATE TABLE owner
(
    owner_id INT AUTO_INCREMENT PRIMARY KEY,
    owner_name VARCHAR(100) NOT NULL,
    gender VARCHAR(10),
    phone VARCHAR(20) UNIQUE,
    email VARCHAR(100),
    address VARCHAR(255)
);

-- =========================================================
-- PROPERTY TABLE
-- =========================================================

CREATE TABLE property
(
    property_id INT AUTO_INCREMENT PRIMARY KEY,
    owner_id INT NOT NULL,
    property_name VARCHAR(100) NOT NULL,
    property_type VARCHAR(50),
    address VARCHAR(255),
    city VARCHAR(100),
    rent_amount DECIMAL(10,2),
    status ENUM('Available','Occupied') DEFAULT 'Available',

    CONSTRAINT fk_property_owner
    FOREIGN KEY(owner_id)
    REFERENCES owner(owner_id)
    ON UPDATE CASCADE
    ON DELETE CASCADE
);

-- =========================================================
-- TENANT TABLE
-- =========================================================

CREATE TABLE tenant
(
    tenant_id INT AUTO_INCREMENT PRIMARY KEY,
    property_id INT NOT NULL,
    tenant_name VARCHAR(100) NOT NULL,
    gender VARCHAR(10),
    phone VARCHAR(20) UNIQUE,
    email VARCHAR(100),
    address VARCHAR(255),
    username VARCHAR(50) UNIQUE NOT NULL,
    password VARCHAR(100) NOT NULL,

    CONSTRAINT fk_tenant_property
    FOREIGN KEY(property_id)
    REFERENCES property(property_id)
    ON UPDATE CASCADE
    ON DELETE CASCADE
);

-- =========================================================
-- RENT TABLE
-- =========================================================

CREATE TABLE rent
(
    rent_id INT AUTO_INCREMENT PRIMARY KEY,
    tenant_id INT NOT NULL,
    amount DECIMAL(10,2) NOT NULL,
    rent_month VARCHAR(20),
    payment_date DATE,
    payment_status ENUM('Paid','Pending') DEFAULT 'Pending',

    CONSTRAINT fk_rent_tenant
    FOREIGN KEY(tenant_id)
    REFERENCES tenant(tenant_id)
    ON UPDATE CASCADE
    ON DELETE CASCADE
);

-- =========================================================
-- COMPLAINT TABLE
-- =========================================================

CREATE TABLE complaint
(
    complaint_id INT AUTO_INCREMENT PRIMARY KEY,
    tenant_id INT NOT NULL,
    complaint_title VARCHAR(100),
    complaint_description TEXT,
    complaint_date DATE,
    complaint_status ENUM('Pending','Resolved')
    DEFAULT 'Pending',

    CONSTRAINT fk_complaint_tenant
    FOREIGN KEY(tenant_id)
    REFERENCES tenant(tenant_id)
    ON UPDATE CASCADE
    ON DELETE CASCADE
);

-- =========================================================
-- SAMPLE ADMIN
-- =========================================================

INSERT INTO admin
(
    username,
    password,
    full_name,
    email,
    phone
)
VALUES
(
    'admin',
    'admin123',
    'System Administrator',
    'admin@property.com',
    '9999999999'
);

-- =========================================================
-- SAMPLE OWNERS
-- =========================================================

INSERT INTO owner
(
    owner_name,
    gender,
    phone,
    email,
    address
)
VALUES
(
    'Ramesh Kumar',
    'Male',
    '9876500001',
    'ramesh@gmail.com',
    'Delhi'
),
(
    'Sunita Sharma',
    'Female',
    '9876500002',
    'sunita@gmail.com',
    'Panipat'
);

-- =========================================================
-- SAMPLE PROPERTIES
-- =========================================================

INSERT INTO property
(
    owner_id,
    property_name,
    property_type,
    address,
    city,
    rent_amount,
    status
)
VALUES
(
    1,
    'Green Villa',
    'House',
    'Sector 12',
    'Panipat',
    15000,
    'Occupied'
),
(
    2,
    'Royal Apartment',
    'Apartment',
    'Model Town',
    'Panipat',
    12000,
    'Available'
);

-- =========================================================
-- SAMPLE TENANTS
-- =========================================================

INSERT INTO tenant
(
    property_id,
    tenant_name,
    gender,
    phone,
    email,
    address,
    username,
    password
)
VALUES
(
    1,
    'Amit Verma',
    'Male',
    '9876500003',
    'amit@gmail.com',
    'Panipat',
    'amit',
    'amit123'
);

-- =========================================================
-- SAMPLE RENT
-- =========================================================

INSERT INTO rent
(
    tenant_id,
    amount,
    rent_month,
    payment_date,
    payment_status
)
VALUES
(
    1,
    15000,
    'July',
    '2026-07-05',
    'Paid'
);

-- =========================================================
-- SAMPLE COMPLAINT
-- =========================================================

INSERT INTO complaint
(
    tenant_id,
    complaint_title,
    complaint_description,
    complaint_date,
    complaint_status
)
VALUES
(
    1,
    'Water Leakage',
    'Water leakage in kitchen.',
    '2026-07-10',
    'Pending'
);