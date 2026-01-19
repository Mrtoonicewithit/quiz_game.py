# Quiz Game

#### Video Demo: [Watch on YouTube](https://youtu.be/k5ww_bnDF44)

#### Description:
This Python code creates a simple interactive quiz game that tests users on various topics including geography, mathematics, science, and general knowledge. The program demonstrates fundamental programming concepts including data structures, loops, conditionals, and user input handling.

#### Data Structure and Question Storage
The code begins by defining a list called questions that contains four dictionary objects. Each dictionary represents a single quiz question with three key components: the question text, multiple choice options, and the correct answer. This structure provides a clean, organized way to store quiz data that can be easily modified or expanded. The questions cover diverse topics - from European geography (France's capital) to basic arithmetic (5+7), astronomy (largest planet), and common knowledge (man's best friend).
The multiple choice format uses letters A through D, making it user-friendly and consistent with standard quiz conventions. Each question's options are stored as a list of strings, while the correct answer is stored as a single letter corresponding to the right choice.

#### Core Quiz Functionality
The run-quiz() function serves as the main engine of the program. It initializes a score counter at zero and then iterates through each question using a for loop. This approach ensures every question is presented systematically and allows for easy scoring.
For each question, the program first displays the question text with a newline for better readability. Then it loops through the options list, printing each choice on a separate line. This creates a clear, formatted presentation that's easy for users to read and understand.

#### User Interaction and Input Validation
The program captures user input using the input() function, prompting users to enter their answer as a letter (A, B, C, or D). The code includes basic input processing by applying .strip() to remove any leading or trailing whitespace and .upper() to convert the answer to uppercase. This preprocessing ensures that user inputs like "a", " b ", or "C" are all handled consistently, making the program more user-friendly.

#### Scoring and Feedback System
After each answer, the program immediately provides feedback. If the user's answer matches the stored correct answer, it displays a green checkmark emoji with "Correct!" and increments the score. If incorrect, it shows a red X emoji with "Wrong!" and reveals the correct answer. This immediate feedback enhances the learning experience and keeps users engaged.

This script uses basic Python concepts like lists, dictionaries, loops, conditionals, functions, and user input. It’s a great example of how to build an interactive program using simple tools. Fixing the if __name__ == "__main__" block is essential for the code to run properly.

Let me know if you’d like help expanding this quiz or adding features like score percentages, categories, or a graphical interface!
#### Author : Tsakani Mabasa.
