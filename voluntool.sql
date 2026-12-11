CREATE DATABASE voluntool;
USE voluntool;

CREATE TABLE USER (
    User_ID INT PRIMARY KEY,
    Email VARCHAR(254) UNIQUE NOT NULL, /* max amount of chars an email address can be */
    Password VARCHAR(128) NOT NULL, /* hashed password */
    First_Name VARCHAR(100) NOT NULL,
    Last_Name VARCHAR(100) NOT NULL
);

CREATE TABLE ORGANIZER (
    User_ID INT PRIMARY KEY,
    Company_Name VARCHAR(50) NOT NULL,
    Rating INT,

    FOREIGN KEY (User_ID)
    REFERENCES USER(User_ID)
    ON DELETE CASCADE
    ON UPDATE RESTRICT
);

CREATE TABLE VOLUNTEER (
    User_ID INT PRIMARY KEY,

    FOREIGN KEY (User_ID)
    REFERENCES USER(User_ID)
    ON DELETE CASCADE
    ON UPDATE RESTRICT
);

CREATE TABLE EVENT (
    Creator_ID INT NOT NULL,
    Event_ID INT PRIMARY KEY,
    Title VARCHAR(40) NOT NULL,
    Description VARCHAR(300),
    Start_Date DATE NOT NULL,
    End_Date DATE NOT NULL,

    FOREIGN KEY (Creator_ID)
    REFERENCES ORGANIZER(User_ID)
    ON DELETE CASCADE
    ON UPDATE RESTRICT
);

CREATE TABLE MANAGES_EVENT (
    Organizer_ID INT,
    Event_ID INT,
    PRIMARY KEY (Organizer_ID, Event_ID),

    FOREIGN KEY (Organizer_ID)
    REFERENCES ORGANIZER(User_ID)
    ON DELETE CASCADE
    ON UPDATE RESTRICT,

    FOREIGN KEY (Event_ID)
    REFERENCES EVENT(Event_ID)
    ON DELETE CASCADE
    ON UPDATE RESTRICT
);

CREATE TABLE POSTING (
    Creator_ID INT NOT NULL,
    Posting_ID INT PRIMARY KEY,
    Title VARCHAR(40) NOT NULL,
    Category VARCHAR(20),
    Description VARCHAR(300),
    Start_Date DATE NOT NULL,
    End_Date DATE NOT NULL,

    FOREIGN KEY (Creator_ID)
    REFERENCES ORGANIZER(User_ID)
    ON DELETE CASCADE
    ON UPDATE RESTRICT    
);

CREATE TABLE MANAGES_POSTING (
    Organizer_ID INT,
    Posting_ID INT,
    PRIMARY KEY (Organizer_ID, Posting_ID),

    FOREIGN KEY (Organizer_ID)
    REFERENCES ORGANIZER(User_ID)
    ON DELETE CASCADE
    ON UPDATE RESTRICT,

    FOREIGN KEY (Posting_ID)
    REFERENCES POSTING(Posting_ID)
    ON DELETE CASCADE
    ON UPDATE RESTRICT
);

CREATE TABLE FORUM (
    Creator_ID INT NOT NULL,
    Permissions ENUM('everyone','organizers') NOT NULL, /* who can post in the forum */
    Forum_ID INT PRIMARY KEY,

    FOREIGN KEY (Creator_ID)
    REFERENCES ORGANIZER(User_ID)
    ON DELETE CASCADE
    ON UPDATE RESTRICT
);

CREATE TABLE MANAGES_FORUM (
    Organizer_ID INT,
    Forum_ID INT,
    PRIMARY KEY (Organizer_ID, Forum_ID),

    FOREIGN KEY (Organizer_ID)
    REFERENCES ORGANIZER(User_ID)
    ON DELETE CASCADE
    ON UPDATE RESTRICT,

    FOREIGN KEY (Forum_ID)
    REFERENCES FORUM(Forum_ID)
    ON DELETE CASCADE
    ON UPDATE RESTRICT
);

CREATE TABLE SHIFT (
    Shift_ID INT,
    Event_ID INT,
    Start_Time DATETIME NOT NULL,
    End_Time DATETIME NOT NULL,
    PRIMARY KEY (Shift_ID, Event_ID),

    FOREIGN KEY (Event_ID)
    REFERENCES EVENT(Event_ID)
    ON DELETE CASCADE
    ON UPDATE RESTRICT    
);

CREATE TABLE MESSAGE (
    Timestamp DATETIME(6), /* high-precision timestamp so messages don't collide */
    Sender_ID INT,
    Forum_ID INT,
    Contents VARCHAR(300) NOT NULL,
    PRIMARY KEY (Timestamp, Forum_ID),

    FOREIGN KEY (Sender_ID)
    REFERENCES USER(User_ID)
    ON DELETE SET NULL /* message stays, sender becomes null */
    ON UPDATE RESTRICT,

    FOREIGN KEY (Forum_ID)
    REFERENCES FORUM(Forum_ID)
    ON DELETE CASCADE
    ON UPDATE RESTRICT   
);

CREATE TABLE PICKS (
    Volunteer_ID INT,
    Shift_ID INT,
    Event_ID INT,
    PRIMARY KEY (Volunteer_ID, Shift_ID, Event_ID),

    FOREIGN KEY (Volunteer_ID)
    REFERENCES VOLUNTEER(User_ID)
    ON DELETE CASCADE
    ON UPDATE RESTRICT,

    FOREIGN KEY (Shift_ID, Event_ID)
    REFERENCES SHIFT(Shift_ID, Event_ID)
    ON DELETE CASCADE
    ON UPDATE RESTRICT
);

CREATE TABLE VIEWS (
    Volunteer_ID INT,
    Posting_ID INT,
    PRIMARY KEY (Volunteer_ID, Posting_ID),

    FOREIGN KEY (Volunteer_ID)
    REFERENCES VOLUNTEER(User_ID)
    ON DELETE CASCADE
    ON UPDATE RESTRICT,

    FOREIGN KEY (Posting_ID)
    REFERENCES POSTING(Posting_ID)
    ON DELETE CASCADE
    ON UPDATE RESTRICT
);

CREATE TABLE ATTENDANCE_RECORD (
    Record_ID INT,
    Volunteer_ID INT,
    Status ENUM('attended', 'did not attend') NOT NULL, /* record created after shift, so only 2 options */
    Shift_ID INT,
    Event_ID INT,
    PRIMARY KEY (Record_ID, Volunteer_ID),

    FOREIGN KEY (Volunteer_ID)
    REFERENCES VOLUNTEER(User_ID)
    ON DELETE CASCADE
    ON UPDATE RESTRICT,

    FOREIGN KEY (Shift_ID, Event_ID)
    REFERENCES SHIFT(Shift_ID, Event_ID)
    ON DELETE SET NULL
    ON UPDATE RESTRICT
);