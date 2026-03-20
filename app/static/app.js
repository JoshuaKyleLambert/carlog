document.addEventListener("click", (event) => {
  const addButton = event.target.closest("[data-add-part]");
  if (addButton) {
    const template = document.getElementById("part-row-template");
    const container = document.getElementById("parts-collection");
    if (template && container) {
      container.appendChild(template.content.cloneNode(true));
    }
    return;
  }

  const removeButton = event.target.closest("[data-remove-part]");
  if (!removeButton) {
    return;
  }

  const rows = document.querySelectorAll("[data-part-row]");
  if (rows.length === 1) {
    rows[0].querySelectorAll("input, textarea").forEach((field) => {
      if (field.type === "number") {
        field.value = field.name.includes("quantity") ? "1" : "";
      } else {
        field.value = "";
      }
    });
    return;
  }

  removeButton.closest("[data-part-row]")?.remove();
});

document.addEventListener("change", (event) => {
  const presetSelect = event.target.closest("[data-schedule-preset]");
  if (!presetSelect || !presetSelect.value) {
    return;
  }

  const payload = document.getElementById("schedule-presets");
  if (!payload) {
    return;
  }

  const presets = JSON.parse(payload.textContent);
  const preset = presets[presetSelect.value];
  if (!preset) {
    return;
  }

  const title = document.querySelector("[data-schedule-title]");
  const interval = document.querySelector("[data-schedule-interval]");
  const priority = document.querySelector("[data-schedule-priority]");
  const description = document.querySelector("[data-schedule-description]");
  const parts = document.querySelector("[data-schedule-parts]");

  if (title) title.value = preset.title;
  if (interval) interval.value = preset.interval;
  if (priority) priority.value = preset.priority;
  if (description) description.value = preset.description;
  if (parts) parts.value = preset.parts;
});
