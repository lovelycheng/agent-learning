/* Agent Learning — tool-calling loop simulator.
 *
 * Lets the learner step through the message flow of one complete
 * tool-calling loop: request → tool_calls → execute → tool result → ... → final answer.
 *
 * Usage in a lesson:
 *   1. Define the scenario BEFORE including this script:
 *        <script>
 *          window.TOOL_LOOP_SCENARIO = {
 *            tools: [ ... ],   // tool schemas sent with the request
 *            steps: [
 *              {
 *                title: "步骤标题",
 *                note:  "这一步发生了什么（允许 HTML）",
 *                code:  "可选：这一步你的代码执行了什么（纯文本，渲染为 pre）",
 *                add:   [ { role, content, name, toolCalls, json, finish } ]
 *              }
 *            ]
 *          };
 *        </script>
 *   2. Mount point: <div class="tool-loop-sim"></div>
 *   3. Include: <script src="../assets/tool-loop-sim.js"></script>
 *
 * Message fields: role (required), name (for tool messages), content (plain text),
 * toolCalls (array of objects, rendered as JSON), json (raw result string), finish.
 */
(function () {
  "use strict";
  var scenario = window.TOOL_LOOP_SCENARIO;
  var mount = document.querySelector(".tool-loop-sim");
  if (!scenario || !mount) return;

  var step = 0;
  var total = scenario.steps.length;

  function esc(s) {
    return String(s)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;");
  }

  function messagesUpTo(n) {
    var msgs = [];
    for (var i = 0; i <= n; i++) {
      (scenario.steps[i].add || []).forEach(function (m) {
        msgs.push({ m: m, isNew: i === n });
      });
    }
    return msgs;
  }

  function render() {
    var s = scenario.steps[step];
    var html = "";

    html += '<details class="sim-tools"><summary>本次请求携带的 tools 数组（'
      + scenario.tools.length + ' 个工具的"说明书"）</summary><pre>'
      + esc(JSON.stringify(scenario.tools, null, 2)) + "</pre></details>";

    html += '<div class="sim-msgs">';
    messagesUpTo(step).forEach(function (item) {
      var m = item.m;
      html += '<div class="sim-msg role-' + esc(m.role) + (item.isNew ? " new" : "") + '">';
      html += '<span class="sim-role">' + esc(m.name ? m.role + " · " + m.name : m.role) + "</span>";
      if (m.finish) html += '<span class="sim-finish">finish_reason: ' + esc(m.finish) + "</span>";
      if (m.content) html += "<p>" + esc(m.content) + "</p>";
      (m.toolCalls || []).forEach(function (tc) {
        html += '<pre class="sim-call">' + esc(JSON.stringify(tc, null, 2)) + "</pre>";
      });
      if (m.json) html += '<pre class="sim-call">' + esc(m.json) + "</pre>";
      html += "</div>";
    });
    html += "</div>";

    html += '<div class="sim-note"><strong>' + esc(s.title) + "</strong><p>" + s.note + "</p>";
    if (s.code) html += '<pre class="sim-code">' + esc(s.code) + "</pre>";
    html += "</div>";

    html += '<div class="sim-controls">';
    html += '<button class="sim-btn" data-act="prev"' + (step === 0 ? " disabled" : "") + ">◀ 上一步</button>";
    html += '<span class="sim-count">' + (step + 1) + " / " + total + "</span>";
    html += '<button class="sim-btn" data-act="next"' + (step === total - 1 ? " disabled" : "") + ">下一步 ▶</button>";
    html += '<button class="sim-btn sim-reset" data-act="reset">重置</button>';
    html += "</div>";

    mount.innerHTML = html;

    mount.querySelectorAll(".sim-btn").forEach(function (btn) {
      btn.addEventListener("click", function () {
        var act = btn.getAttribute("data-act");
        if (act === "prev" && step > 0) step--;
        if (act === "next" && step < total - 1) step++;
        if (act === "reset") step = 0;
        render();
      });
    });

    var msgs = mount.querySelector(".sim-msgs");
    if (msgs) msgs.scrollTop = msgs.scrollHeight;
  }

  render();
})();
