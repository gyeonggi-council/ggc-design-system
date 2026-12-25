/* 유형 견본 전용 — 주소의 ?look= 을 <html data-ggc-look> 으로 옮긴다. 서비스는 이 파일을 쓰지 않고 <html> 에 직접 적는다 */
(function () {
  "use strict";
  var look = new URLSearchParams(location.search).get("look");
  if (look) document.documentElement.setAttribute("data-ggc-look", look);
  document.addEventListener("DOMContentLoaded", function () {
    if (look) document.querySelectorAll('a[href$=".html"]').forEach(function (a) { a.setAttribute("href", a.getAttribute("href") + "?look=" + encodeURIComponent(look)); });
    document.querySelectorAll("form").forEach(function (f) { f.addEventListener("submit", function (e) { e.preventDefault(); }); });
    /* 3번 현황 — 내 할 일이 먼저, 집계는 아래. 눈에 보이는 순서와 Tab 순서가 같게 마크업에서 옮긴다 */
    var strip = document.querySelector(".ggc-stat-strip"), grid = document.querySelector(".ggc-work-grid");
    if (look === "single" && strip && grid) grid.after(strip);
    /* 고른 요구의 이름을 제목에 */
    var picks = [].slice.call(document.querySelectorAll(".lk-rows button"));
    picks.forEach(function (b) {
      b.addEventListener("click", function () {
        picks.forEach(function (x) { x.removeAttribute("aria-current"); }); b.setAttribute("aria-current", "true");
        ["tk-t", "tk-info-t"].forEach(function (id) { document.getElementById(id).textContent = b.querySelector(".t").textContent; });
        document.getElementById("tk-from").textContent = b.dataset.from;
      });
    });
    /* 목록 거르기 */
    var form = document.querySelector(".ggc-work-filter"); if (!form) return;
    var q = form.querySelector('[type="search"]'), list = document.querySelector(".lk-list"), items = [].slice.call(document.querySelectorAll("tr[data-state], .lk-list > [data-state]"));
    function filter() {
      var s = form.querySelector('[name="lk-s"]:checked').value, t = q.value.trim(), n = 0;
      items.forEach(function (r) { r.hidden = !!s && r.dataset.state !== s || !!t && r.textContent.indexOf(t) < 0; if (!r.hidden && r.tagName === "TR") n++; });
      list.toggleAttribute("data-all", !!s || !!t);
      document.querySelector("[data-lk-count]").textContent = n + "건";
    }
    list.querySelector("[data-lk-rest]").addEventListener("click", function () { list.setAttribute("data-all", ""); });
    form.addEventListener("input", filter); form.addEventListener("change", filter);
  });
})();
