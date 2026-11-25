document.querySelectorAll("[data-multiple-choice-question]").forEach((question) => {
    const options = [...question.querySelectorAll('input[type="checkbox"]')];
    const checkButton = question.querySelector(".lesson-multiple-choice-check");
    const feedback = question.querySelector(".lesson-multiple-choice-feedback");

    const clearOptionFeedback = () => {
        options.forEach((option) => {
            const label = option.closest(".lesson-multiple-choice-option");
            label.classList.remove("is-correct", "is-incorrect");
            label.querySelector("[data-option-feedback]").textContent = "";
        });
    };

    checkButton.addEventListener("click", () => {
        const selectedOptions = options.filter((option) => option.checked);

        if (selectedOptions.length === 0) {
            clearOptionFeedback();
            question.classList.remove("has-correct-answer", "has-incorrect-answer");
            feedback.textContent = "Wähle mindestens eine Antwort aus.";
            return;
        }

        const isCorrect = options.every((option) => {
            const answerIsCorrect = option.dataset.correct === "true";
            const selectionIsCorrect = option.checked === answerIsCorrect;
            const label = option.closest(".lesson-multiple-choice-option");
            const optionFeedback = label.querySelector("[data-option-feedback]");

            label.classList.toggle(
                selectionIsCorrect ? "is-correct" : "is-incorrect",
                true,
            );
            optionFeedback.textContent = selectionIsCorrect
                ? answerIsCorrect
                    ? "Richtig ausgewählt"
                    : "Richtig nicht ausgewählt"
                : answerIsCorrect
                    ? "Richtig wäre: auswählen"
                    : "Falsch ausgewählt";

            return selectionIsCorrect;
        });

        question.classList.toggle("has-correct-answer", isCorrect);
        question.classList.toggle("has-incorrect-answer", !isCorrect);
        feedback.textContent = isCorrect
            ? "Richtig! Du hast alle passenden Antworten ausgewählt."
            : "Deine Antwort ist noch nicht richtig. Die Hinweise an den Antworten zeigen dir, was du ändern musst.";
    });

    options.forEach((option) => {
        option.addEventListener("change", () => {
            if (
                question.classList.contains("has-correct-answer")
                || question.classList.contains("has-incorrect-answer")
            ) {
                clearOptionFeedback();
                question.classList.remove("has-correct-answer", "has-incorrect-answer");
                feedback.textContent = "Prüfe deine geänderte Auswahl erneut.";
            }
        });
    });
});
