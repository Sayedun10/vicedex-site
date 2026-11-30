// Vicedex Properties: shared form handling and small reveal effect.
// Set FORM_ENDPOINT to an approved form service URL (for example a Google Apps Script web app) to
// receive submissions directly. Until then the form opens a pre-filled email so no lead is lost.
const FORM_ENDPOINT = "";
const TO_EMAIL = "vicedexinfo@gmail.com";

document.documentElement.classList.add("js");

document.querySelectorAll("form[data-form]").forEach(form => {
  form.addEventListener("submit", async e => {
    e.preventDefault();
    const kind = form.dataset.form;
    const data = Object.fromEntries(new FormData(form));
    if ("sms_consent" in data || form.querySelector("[name=sms_consent]")) {
      data.sms_consent = data.sms_consent === "yes" ? "yes" : "no";
      const lbl = form.querySelector("label[for$=sms]");
      data.consent_text = data.sms_consent === "yes" && lbl ? lbl.innerText.trim() : "";
    }
    data.form = kind;
    data.page = location.pathname;
    data.submitted_at = new Date().toISOString();
    const ok = form.querySelector(".ok");
    let sent = false;
    if (FORM_ENDPOINT) {
      try {
        const r = await fetch(FORM_ENDPOINT, { method: "POST", headers: { "Content-Type": "text/plain;charset=utf-8" }, body: JSON.stringify(data) });
        sent = r.ok || r.type === "opaque";
      } catch (err) { console.error(err); }
    }
    if (!sent) {
      const subject = kind === "buyer" ? "Buyers list: " + (data.name || "") : "Offer request: " + (data.address || "");
      const body = Object.entries(data).map(([k, v]) => k + ": " + v).join("\n");
      location.href = "mailto:" + TO_EMAIL + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(body);
      if (ok) ok.innerHTML = ok.dataset.mail;
    }
    if (ok) ok.classList.add("show");
    form.querySelector("button[type=submit]").disabled = true;
  });
});

if ("IntersectionObserver" in window) {
  const io = new IntersectionObserver(es => es.forEach(x => { if (x.isIntersecting) { x.target.classList.add("in"); io.unobserve(x.target); } }), { rootMargin: "0px 0px -8% 0px" });
  document.querySelectorAll(".rv").forEach(el => io.observe(el));
} else {
  document.querySelectorAll(".rv").forEach(el => el.classList.add("in"));
}
