# Functional Testing: IPv4 Address Validator

The objective of this exercise is to design functional test cases from a specification provided below without inspecting an implementation or running code.

## Exercise

A laptop needs to be connected to the campus network using a manually configured IPv4 address. 

The IT administrator asks you to enter an IPv4 address manually. Before saving it, the system checks whether the address has the correct format.

## Specification

For this exercise, the IPv4 address must satisfy the following conditions:

1. It contains exactly four numbers, called octet. 
2. These numbers should be separated by three dots (`.`).
3. Each octet contains only decimal digits (`0`–`9`).
4. Each octet contains between one and three digits.
5. The numerical value of each octet is between 0 and 255 inclusive. 
<!-- Additionally, the IPv4 address must be checked to ensure that it is not:
A private IP address (e.g., 192.168.1.1).
A loopback address (e.g., 127.0.0.1).
An unspecified address (0.0.0.0). -->
A broadcast address (e.g., 255.255.255.255).
6. Leading zeros are not allowed in any octet, except when the octet consists of the single digit 0.
7. Spaces, letters, and other special characters are not allowed.

The program should display "Valid" if the IPv4 address meets all the given conditions. Otherwise, it should display "Invalid".

## Example

| Condition | Valid input | Invalid input | What it tests |
|---|---|---|---|
| Exactly four parts | `192.168.1.1` | `192.168.1` | Whether the validator accepts four parts and rejects an address with only three. |

## What to do
Look at each condition in the specification. For every condition, give:

1. One example of a valid input.
2. One example of an invalid input.
3. A short explanation of why each input is valid or invalid.
