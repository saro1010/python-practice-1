

# Password Strength Checker 
### This repository contains my first python practice for the Daneshkar course.(practice - L2-01)

This project is a Python program that checks the strength of a user's password based on 8 security filters.

___

---

***


#### 📌 The program asks the user for a username and password, validates the inputs, and finally prints:


+ The result of each security filter (pass/fail)

+ The final score (0–8)

+ The password security level

+ Reasons for each failed filter
___

---

***

## Features


+ ✔️ Input Handling

+ ✔️ Get username from user

+ ✔️ Get password from user

+ ✔️ Do NOT accept empty inputs (ask again)

<br>

#### 8 Security Filters (1 point each)

+ The password must:

+ Be longer than 8 characters

+ Contain at least one English letter

+ Contain at least one special character (!, @, $, (, ))

+ Contain at least one uppercase English letter

+ Not be identical to the username

+ Not be the swapcase version of the username

+ Not be a special-character–replacement version of the username

<br>

### 🧪 Example Outputs

Examples shown in the assignment (page 3) include cases such as:

Very weak password: short, no letters, no special chars

Medium password: meets most filters except username-based pattern

Strong password: passes all 8 filters

Each result prints:

Filters with ❌ or ✅

Final Score: e.g., 3 out of 8

Security Level: Very Weak / Weak / Medium / Strong

Tips for improvement
