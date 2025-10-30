# North Sussex Judo Fee Calculator

This is a simple Python console application designed to calculate the total monthly training costs for athletes at the North Sussex Judo club.

It calculates fees based on the athlete's training plan, the number of competitions they enter, and any private coaching hours they receive.

## Features

* **Calculate Monthly Costs:** Automatically calculates the total monthly fee for an athlete.
* **Variable Training Plans:** Handles different fee structures for "Beginner", "Intermediate", and "Elite" plans.
* **Competition Fees:** Adds competition costs only for "Intermediate" and "Elite" athletes.
* **Private Tuition:** Calculates costs for private coaching based on an hourly rate.
* **Weight Class Comparison:** Compares an athlete's current weight to the upper limit of their chosen competition category.
* **Multiple Athletes:** Allows you to register and calculate costs for multiple athletes in a single session.

## How to Use

1.  Make sure you have Python 3 installed on your computer.
2.  Clone or download this repository.
3.  Open your terminal or command prompt.
4.  Navigate to the folder where `cal.py` is located.
5.  Run the script:
    ```bash
    python cal.py
    ```
6.  Follow the on-screen prompts to enter the athlete's details. A summary of their costs will be displayed.

## Cost Structure

* **Training Plans (per month):**
    * Beginner: LKR 40,000.00
    * Intermediate: LKR 50,000.00
    * Elite: LKR 56,000.00
* **Private Tuition:** LKR 3,786.00 per hour
* **Competition Fee:** LKR 8,800.00 per competition (Intermediate/Elite only)
