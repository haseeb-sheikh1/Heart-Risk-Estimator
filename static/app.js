const names = ["Age","Sex","ChestPainType","RestingBP","Cholesterol","FastingBS","RestingECG","MaxHR","ExerciseAngina","Oldpeak","ST_Slope"];
const labels = {
  Age:"Age (years)", RestingBP:"Resting blood pressure (mmHg)",
  Cholesterol:"Total cholesterol (mg/dL)", MaxHR:"Maximum heart rate (bpm)",
  FastingBS:"Fasting blood sugar above 120 mg/dL", RestingECG:"Resting ECG",
  ExerciseAngina:"Angina during exercise", ST_Slope:"ST slope at peak exercise",
  Oldpeak:"Exercise ST depression", ChestPainType:"Chest pain type"
};
const choices = {
  Sex:{M:"Male", F:"Female"},
  ChestPainType:{ASY:"Asymptomatic", ATA:"Atypical angina", NAP:"Non-anginal pain", TA:"Typical angina"},
  FastingBS:{0:"No", 1:"Yes"}, ExerciseAngina:{N:"No", Y:"Yes"},
  RestingECG:{Normal:"Normal", ST:"ST-T abnormality", LVH:"Left ventricular hypertrophy"}
};
const form = document.querySelector("#patient-form");
const error = document.querySelector("#error");
const fields = document.querySelector("#fields");
async function init() {
  const response = await fetch("/api/options");
  if (!response.ok) throw new Error("Could not load model options.");
  const options = await response.json();
  for (const name of names) {
    const field = document.createElement("div");
    field.className = "field";
    const label = document.createElement("label");
    label.htmlFor = "input-" + name;
    label.textContent = labels[name] || name;
    const input = document.createElement(options.categorical[name] ? "select" : "input");
    input.name = name;
    input.id = "input-" + name;
    input.required = true;
    if (options.categorical[name]) {
      for (const value of options.categorical[name]) input.add(new Option(choices[name]?.[value] || value, value));
    } else {
      const range = options.numeric[name];
      input.type = "number";
      input.min = range.min;
      input.max = range.max;
      input.step = name === "Age" ? "1" : "any";
      input.value = range.default;
    }
    const values = options.categorical[name];
    if (values && values.length === 2) {
      const group = document.createElement("div");
      group.className = "segments";
      group.setAttribute("role", "radiogroup");
      label.id = "label-" + name;
      label.removeAttribute("for");
      group.setAttribute("aria-labelledby", label.id);
      values.forEach((value, index) => {
        const option = document.createElement("label");
        const radio = document.createElement("input");
        radio.type = "radio";
        radio.name = name;
        radio.value = value;
        radio.checked = index === 0;
        const text = document.createElement("span");
        text.textContent = choices[name]?.[value] || value;
        option.append(radio, text);
        group.append(option);
      });
      field.append(label, group);
    } else {
      field.append(label, input);
    }
    fields.append(field);
    if (name === "Cholesterol") {
      const unknown = document.createElement("label");
      unknown.className = "check";
      const box = document.createElement("input");
      box.type = "checkbox";
      box.id = "unknown";
      box.addEventListener("change", () => { input.disabled = box.checked; });
      unknown.append(box, " I don't know my cholesterol");
      field.append(unknown);
    }
  }
  for (const [name, value] of Object.entries(options.metrics)) {
    const item = document.createElement("div");
    item.textContent = name.toUpperCase() + " " + (value * 100).toFixed(1) + "%";
    document.querySelector("#metrics").append(item);
  }
  document.querySelector("#submit").disabled = false;
}
form.addEventListener("submit", async event => {
  event.preventDefault();
  error.textContent = "";
  document.querySelector("#result").textContent = "Calculating…";
  const data = Object.fromEntries(new FormData(form));
  for (const key of ["Age","RestingBP","Cholesterol","FastingBS","MaxHR","Oldpeak"]) {
    data[key] = Number(data[key]);
  }
  if (document.querySelector("#unknown").checked) data.Cholesterol = null;
  try {
    const response = await fetch("/api/predict", {method:"POST", headers:{"Content-Type":"application/json"}, body:JSON.stringify(data)});
    if (!response.ok) throw new Error("Prediction failed. Check the measurements.");
    const result = await response.json();
    const card = document.querySelector("#result");
    card.replaceChildren();
    const title = document.createElement("strong");
    title.className = "score";
    title.textContent = (result.probability * 100).toFixed(1) + "%";
    const badge = document.createElement("span");
    badge.className = "badge";
    badge.textContent = result.label;
    const note = document.createElement("p");
    note.textContent = "Threshold: " + (result.threshold * 100).toFixed(1) + "%. " + result.note;
    card.append(title, badge, note);
    document.querySelector("#estimate-panel").scrollIntoView({
      behavior: window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "instant" : "smooth",
      block: "start"
    });

  } catch (err) { document.querySelector("#result").textContent = "Estimate unavailable."; error.textContent = err.message; }
});
init().catch(err => { error.textContent = err.message; });
