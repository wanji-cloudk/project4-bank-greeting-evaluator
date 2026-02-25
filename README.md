Bank Greeting Evaluator:
​A simple Python script that assigns a monetary value to a greeting based on its content.

​💰 Payout Rules
​The program evaluates input using the following logic:
Condition
Payout
Starts with "hello"
$0
Starts with "h" (but not "hello")
$20
Anything else
$100

cd project

### To run the script, execute:
```bash
python bank.py
```

### App Output

![Screenshot](https://raw.githubusercontent.com/wanji-cloudk/project4-bank-greeting-evaluator/main/Screenshot%202026-02-25%20132545.png)

#### Running Tests
To run test on bank.py,and to ensure that the script functions as intended execute the following command:
```bash
pytest test_bank.py
```

### Pytest Results

![Pytest Results](https://raw.githubusercontent.com/wanji-cloudk/project4-bank-greeting-evaluator/main/pytest%20test_bank.py.png)

#### Run Locally
clone the project

git clone https://github.com/wanji-cloudk/bank.git

### Authers:
This project is developed by(https://www.github.com/wanji-cloudk)

### Contributing:
You are always welcome to contribute to this project and kindly submit a pull requst to any improment you've made,Your input can help make the bank greeting Evaluator script even better for users.

### Conclusion:
​A simple Python program that determines the "value" of a greeting based on specific criteria. Inspired by the classic Seinfeld trope, this script rewards polite (or very specific) greetings with different monetary values.

requirements.txt
# No external dependencies required for bank.py
# Testing framework
pytest==8.0.0
(https://github.com/wanji-cloudk/project4-bank-greeting-evaluator.git)
