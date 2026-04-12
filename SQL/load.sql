LOAD DATA INFILE 'Doctor.csv'
INTO TABLE Doctor
FIELDS TERMINATED BY ','
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(Doctor_ID, Name, Specialty, Medical_License, Phone);

LOAD DATA INFILE 'Nurse.csv'
INTO TABLE Nurse
FIELDS TERMINATED BY ','
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(Nurse_ID, Name, Specialty, Medical_License, Phone);

LOAD DATA INFILE 'Receptionist.csv'
INTO TABLE Receptionist
FIELDS TERMINATED BY ','
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(Receptionist_ID, Name, Phone, Desk_Number);

LOAD DATA INFILE 'Room.csv'
INTO TABLE Room
FIELDS TERMINATED BY ','
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(Room_Number, Room_Type, Capacity, Availability_Status);

LOAD DATA INFILE 'Insurance.csv'
INTO TABLE Insurance
FIELDS TERMINATED BY ','
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(Insurance_ID, Provider_Name, Policy_Number, Coverage_Type);

LOAD DATA INFILE 'Patient.csv'
INTO TABLE Patient
FIELDS TERMINATED BY ','
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(Patient_ID, Name, Date_of_Birth, Address, Phone, Severity, Reason_For_Visit, 
Doctor_ID, Nurse_ID, Receptionist_ID, Room_Number, Insurance_ID);
