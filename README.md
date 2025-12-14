Many-to-Many Object Relationships Lab
Description

This project models a many-to-many relationship between Authors and Books using Python object-oriented programming. The relationship is managed through an intermediary Contract class, which acts as the single source of truth connecting authors to books while storing additional relationship data such as contract date and royalties.

This design mirrors real-world systems and database join tables, allowing multiple authors to be associated with multiple books in a clean, scalable way.

Project Structure

The application consists of three core classes:

Book
Represents a book that can have multiple authors through contracts.

Author
Represents an author who can be associated with multiple books through contracts.

Contract
Acts as a join class connecting authors and books. It stores metadata about the relationship, including contract date and royalties earned.

Relationships

This project implements a many-to-many relationship:

An author can write many books
A book can have many authors
Neither class owns the relationship directly
All relationships are stored and queried through the Contract class

The Contract class serves as the single source of truth for all relationships.

Features

Book

Stores a title

Tracks all book instances

Retrieves related contracts

Retrieves related authors through contracts

Author

Stores a name

Tracks all author instances

Retrieves related contracts

Retrieves related books through contracts

Can sign new contracts with books

Calculates total royalties earned across all contracts

Contract

Connects one author and one book

Stores date and royalty information

Validates all attributes on creation

Tracks all contract instances

Filters contracts by date

Design Principles

One source of truth for relationships

No duplicate data storage

Relationships are queried dynamically

Join class owns relationship metadata

Scales cleanly and mirrors database design

Testing

All functionality is verified using pytest. Tests validate:

Object initialization

Relationship integrity

Type validation

Relationship traversal

Aggregation logic

Class-level query methods

How to Run Tests

Run the full test suite using pytest to ensure all relationships and validations behave as expected.

Notes

This project focuses on understanding and implementing object relationships rather than UI or user interaction. The primary goal is to practice translating conceptual relationship models into clean, maintainable Python code.