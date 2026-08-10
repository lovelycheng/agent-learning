/* Agent Learning — minimal quiz widget.
 *
 * Usage in a lesson:
 *   <div class="quiz" data-answer="1">
 *     <p class="q-title">问题文本</p>
 *     <button class="q-option">选项 A</button>
 *     <button class="q-option">选项 B</button>
 *     <p class="q-feedback" data-correct="答对时显示的解析" data-wrong="答错时显示的提示"></p>
 *   </div>
 *   <script src="../assets/quiz.js"></script>
 *
 * data-answer = index (0-based) of the correct option.
 * Options should all be the same length (see course convention).
 */
(function () {
  "use strict";
  document.querySelectorAll(".quiz").forEach(function (quiz) {
    var answer = parseInt(quiz.getAttribute("data-answer"), 10);
    var options = quiz.querySelectorAll(".q-option");
    var feedback = quiz.querySelector(".q-feedback");
    var answered = false;

    options.forEach(function (btn, i) {
      btn.addEventListener("click", function () {
        if (answered) return;
        answered = true;
        if (i === answer) {
          btn.classList.add("correct");
          feedback.textContent = feedback.getAttribute("data-correct") || "✓ 正确";
          feedback.classList.add("good");
        } else {
          btn.classList.add("wrong");
          options[answer].classList.add("correct");
          feedback.textContent = feedback.getAttribute("data-wrong") || "✗ 再想想";
          feedback.classList.add("bad");
        }
      });
    });
  });
})();
