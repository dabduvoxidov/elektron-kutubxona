// Forma validatsiyasi (NFR-02): kliyent tomonida tezkor tekshiruv; server tomonida ham tekshiriladi.
document.addEventListener("DOMContentLoaded", function () {
  var today = new Date().toISOString().slice(0, 10);
  document.querySelectorAll("form[data-validate]").forEach(function (form) {
    var due = form.querySelector("[name=due_date]");
    if (due && form.querySelector("[name=copy]")) { due.min = today; }
    form.addEventListener("submit", function (e) {
      var errors = [];
      form.querySelectorAll(".js-err").forEach(function (n) { n.remove(); });
      function fail(el, msg) {
        errors.push(msg);
        var s = document.createElement("div"); s.className = "err js-err"; s.textContent = msg;
        el.parentNode.appendChild(s);
      }
      form.querySelectorAll("input[required],select[required]").forEach(function (el) {
        if (!el.value.trim()) fail(el, "Bu maydon to'ldirilishi shart");
      });
      var isbn = form.querySelector("[name=isbn]");
      if (isbn && isbn.value && !/^[0-9\-]{10,17}$/.test(isbn.value)) fail(isbn, "ISBN 10-17 ta raqam/defisdan iborat bo'lsin");
      var year = form.querySelector("[name=year]");
      if (year && year.value && (year.value < 1000 || year.value > 2100)) fail(year, "Yil 1000 dan 2100 gacha bo'lsin");
      var phone = form.querySelector("[name=phone]");
      if (phone && phone.value && !/^\+?[0-9 \-]{7,20}$/.test(phone.value)) fail(phone, "Telefon raqami noto'g'ri");
      var d = form.querySelector("[name=due_date]");
      if (d && d.value && form.querySelector("[name=copy]") && d.value <= today) fail(d, "Muddat kelajakdagi sana bo'lsin");
      if (errors.length) e.preventDefault();
    });
  });
});
