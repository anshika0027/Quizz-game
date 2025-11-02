import streamlit as st

def main():
    st.title("Quiz Time!")

    questions = [
        {
            "question": "Which planet is known as the Red Planet?",
            "options": ["Earth", "Mars", "Jupiter", "Saturn"],
            "correct_answer": "B",
            "answers": {"A": "Earth", "B": "Mars", "C": "Jupiter", "D": "Saturn"}
        },
        {
            "question": "Who painted the famous artwork 'The Starry Night'?",
            "options": ["Leonardo da Vinci", "Vincent van Gogh", "Pablo Picasso", "Claude Monet"],
            "correct_answer": "B",
            "answers": {"A": "Leonardo da Vinci", "B": "Vincent van Gogh", "C": "Pablo Picasso", "D": "Claude Monet"}
        },
        {
            "question": "Which element has the chemical symbol 'H'?",
            "options": ["Helium", "Oxygen", "Hydrogen", "Nitrogen"],
            "correct_answer": "C",
            "answers": {"A": "Helium", "B": "Oxygen", "C": "Hydrogen", "D": "Nitrogen"}
        },
        {
            "question": "Who wrote the famous novel 'To Kill a Mockingbird'?",
            "options": ["F. Scott Fitzgerald", "Harper Lee", "Jane Austen", "J.K. Rowling"],
            "correct_answer": "B",
            "answers": {"A": "F. Scott Fitzgerald", "B": "Harper Lee", "C": "Jane Austen", "D": "J.K. Rowling"}
        }
    ]

    score = 0
    for i, q in enumerate(questions):
        st.write(f"Q{i+1}: {q['question']}")
        answer = st.radio("Choose your answer:", options=list(q["answers"].keys()), format_func=lambda x: f"{x}) {q['answers'][x]}")
        if st.button("Submit", key=i):
            if answer == q['correct_answer']:
                st.success("Correct!")
                score += 1
            else:
                st.error(f"Incorrect. The correct answer is {q['correct_answer']}.")
            st.write("....................................")

    st.write(f"Quiz finished! Your final score is {score}/{len(questions)}.")

if __name__ == "__main__":
    main()
