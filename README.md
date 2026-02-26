# Many-to-Many Relationships Lab – Book Contracts

## Overview
This project implements a many-to-many relationship between Authors and Books using a Contract class as an intermediary.

## Models Implemented

### Author
- Stores author name
- Can view related contracts
- Can view related books
- Can sign contracts
- Calculates total royalties

### Book
- Stores book title
- Can view related contracts
- Can view related authors

### Contract
- Connects Author and Book
- Stores contract date and royalties
- Validates input types
- Can filter contracts by date

## Key Concepts Demonstrated
- Many-to-many relationships
- Class attributes (`all`)
- Property validation
- Aggregation methods
- Class methods
- Test-driven development

## Test Results
All 14 tests are passing successfully.
All tests are passing as expected. Screenshot:

![Pytest Passed](screenshots/pytest_passed.png)