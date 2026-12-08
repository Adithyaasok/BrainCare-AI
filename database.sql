-- ==========================================================
-- BrainCare AI - An Intelligent EEG-Based Clinical Decision Support System for Epileptic Seizure Detection
-- Database Schema for MySQL / XAMPP
-- ==========================================================

CREATE DATABASE IF NOT EXISTS `seizureDB`
CHARACTER SET utf8mb4 
COLLATE utf8mb4_unicode_ci;

USE `seizureDB`;

-- ----------------------------------------------------------
-- Table 1: Doctors
-- Stores authorized hospital doctor credentials provisioned by hospital IT
-- ----------------------------------------------------------
CREATE TABLE IF NOT EXISTS `Doctors` (
    `DoctorID` INT AUTO_INCREMENT PRIMARY KEY,
    `DoctorName` VARCHAR(100) NOT NULL,
    `Username` VARCHAR(50) NOT NULL UNIQUE,
    `Password` VARCHAR(255) NOT NULL,
    `Email` VARCHAR(100) NOT NULL UNIQUE,
    `CreatedAt` DATETIME DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

-- ----------------------------------------------------------
-- Table 2: Patients
-- Stores patient clinical records and personal demographics
-- ----------------------------------------------------------
CREATE TABLE IF NOT EXISTS `Patients` (
    `PatientID` INT AUTO_INCREMENT PRIMARY KEY,
    `DoctorID` INT NOT NULL,
    `PatientName` VARCHAR(100) NOT NULL,
    `Age` INT NOT NULL,
    `Gender` VARCHAR(20) NOT NULL,
    `Phone` VARCHAR(15) DEFAULT NULL,
    `Email` VARCHAR(100) DEFAULT NULL,
    `MedicalHistory` TEXT DEFAULT NULL,
    `CreatedAt` DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (`DoctorID`) REFERENCES `Doctors`(`DoctorID`) ON DELETE CASCADE
) ENGINE=InnoDB;

-- ----------------------------------------------------------
-- Table 3: EEG_Analysis
-- Stores diagnostic EEG recording records
-- ----------------------------------------------------------
CREATE TABLE IF NOT EXISTS `EEG_Analysis` (
    `AnalysisID` INT AUTO_INCREMENT PRIMARY KEY,
    `PatientID` INT NOT NULL,
    `FileName` VARCHAR(255) NOT NULL,
    `Prediction` VARCHAR(20) NOT NULL,
    `ConfidenceScore` DECIMAL(5, 2) NOT NULL,
    `AnalysisDate` DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (`PatientID`) REFERENCES `Patients`(`PatientID`) ON DELETE CASCADE
) ENGINE=InnoDB;

-- ----------------------------------------------------------
-- Default Hospital Doctor Account
-- Username: doctor
-- Password: password123 (hashed via werkzeug)
-- ----------------------------------------------------------
INSERT IGNORE INTO `Doctors` (`DoctorID`, `DoctorName`, `Username`, `Password`, `Email`) 
VALUES (1, 'Dr. Rajesh Kumar', 'doctor', 'scrypt:32768:8:1$uK8G0q7VqgL5K7L8$9b09a47343e5c9a0c0e5a88cb78637505dca48c1a6b4122d64fce571a8a29a67a050bb7f9a1dfcb28e83be692095d529ca66a27e7ff5ce4bcf7f8f94d2c8ea45', 'doctor@braincare.org');
