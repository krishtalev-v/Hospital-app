import { ApiError } from "./api.js";
import { el } from "./dom.js";

const dialog = document.querySelector("#record-dialog");

const INPUT_TYPES = {
  text: "text",
  email: "email",
  integer: "number",
  decimal: "number",
  date: "date",
  datetime: "datetime-local",
};

/**
 * Show the create/edit form in a modal dialog.
 * `save(values)` sends the values to the API; the dialog stays open and shows the error if it throws.
 * Resolves to true when the record was saved, false when the dialog was cancelled.
 */
export function openRecordForm({ resource, record, lookups, save }) {
  const fields = resource.fields.filter((field) => !field.readOnly);
  const isNew = record === undefined;

  return new Promise((resolve) => {
    let saved = false;
    const errorBox = el("div", { className: "form-error", role: "alert" });
    const submitButton = el("button", { type: "submit", className: "primary" }, "Зберегти");

    const form = el(
      "form",
      { onSubmit: submit },
      el("h2", {}, isNew ? `${resource.title}: новий запис` : `${resource.title}: запис #${record.id}`),
      fields.map((field) => fieldRow(field, isNew ? field.default?.() : record[field.name], lookups)),
      errorBox,
      el(
        "div",
        { className: "form-actions" },
        el("button", { type: "button", onClick: () => dialog.close() }, "Скасувати"),
        submitButton,
      ),
    );

    async function submit(event) {
      event.preventDefault();
      submitButton.disabled = true;
      errorBox.replaceChildren();
      try {
        await save(readValues(form, fields, { omitEmpty: isNew }));
        saved = true;
        dialog.close();
      } catch (error) {
        errorBox.replaceChildren(...describeError(error, fields));
      } finally {
        submitButton.disabled = false;
      }
    }

    dialog.addEventListener("close", () => resolve(saved), { once: true });
    dialog.replaceChildren(form);
    dialog.showModal();
  });
}

function fieldRow(field, value, lookups) {
  const id = `field-${field.name}`;
  return el(
    "label",
    { className: "field", for: id },
    el("span", {}, field.label, field.required ? " *" : ""),
    createInput(field, value, lookups, id),
  );
}

function createInput(field, value, lookups, id) {
  const common = { id, name: field.name, required: field.required };
  switch (field.type) {
    case "textarea":
      return el("textarea", { ...common, rows: 3 }, value ?? "");
    case "enum":
      return select(common, field.options.map((option) => [option, option]), value);
    case "ref":
      return select(common, [...lookups.get(field.ref)], value);
    default:
      return el("input", {
        ...common,
        type: INPUT_TYPES[field.type],
        value: toInputValue(field, value),
        maxlength: field.maxLength,
        min: field.min,
        step: field.type === "decimal" ? "0.01" : undefined,
      });
  }
}

/** A <select> with an empty choice; a current value missing from `options` is kept as "#id". */
function select(props, options, value) {
  const choices = [["", "—"], ...options];
  if (value != null && !options.some(([optionValue]) => optionValue === value)) {
    choices.push([value, `#${value}`]);
  }
  return el(
    "select",
    props,
    choices.map(([optionValue, label]) =>
      el("option", { value: optionValue, selected: optionValue === value }, label),
    ),
  );
}

function toInputValue(field, value) {
  if (value == null) return "";
  // datetime-local inputs take minutes precision: "2026-12-20T10:00".
  return field.type === "datetime" ? value.slice(0, 16) : value;
}

/** Form values for the API; on create, empty fields are left out so database defaults apply. */
function readValues(form, fields, { omitEmpty }) {
  const data = new FormData(form);
  const values = {};
  for (const field of fields) {
    const raw = data.get(field.name).trim();
    if (raw === "" && omitEmpty) continue;
    values[field.name] = raw === "" ? null : parseValue(field, raw);
  }
  return values;
}

function parseValue(field, raw) {
  return field.type === "integer" || field.type === "ref" ? Number(raw) : raw;
}

function describeError(error, fields) {
  if (!(error instanceof ApiError) || error.fieldErrors.length === 0) {
    return [el("p", {}, error.message)];
  }
  const labelOf = (name) => fields.find((field) => field.name === name)?.label ?? name;
  return error.fieldErrors.map(({ field, message }) => el("p", {}, `${labelOf(field)}: ${message}`));
}
