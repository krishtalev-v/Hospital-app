/**
 * The tables shown on the site and how each field is displayed and edited.
 *
 * Field types: text, textarea, email, integer, decimal, date, datetime, enum, ref.
 * `ref` points to another resource; `default` pre-fills the create form;
 * `readOnly` fields are shown in the table but never sent to the API.
 * Enum options mirror hospital_api/enums.py.
 */

/** Today's local date as YYYY-MM-DD (the Swedish locale formats dates that way). */
const today = () => new Date().toLocaleDateString("sv-SE");

const personName = (record) => [record.last_name, record.first_name, record.patronymic].filter(Boolean).join(" ");

const PERSON_FIELDS = [
  { name: "last_name", label: "Прізвище", type: "text", required: true, maxLength: 50 },
  { name: "first_name", label: "Ім'я", type: "text", required: true, maxLength: 50 },
  { name: "patronymic", label: "По батькові", type: "text", maxLength: 50 },
];

const PHONE = { name: "phone", label: "Телефон", type: "text", maxLength: 20 };

export const RESOURCES = [
  {
    path: "patients",
    title: "Пацієнти",
    recordTitle: personName,
    fields: [
      ...PERSON_FIELDS,
      { name: "birth_date", label: "Дата народження", type: "date", required: true },
      { name: "sex", label: "Стать", type: "enum", options: ["Ч", "Ж"] },
      PHONE,
      { name: "address", label: "Адреса", type: "textarea" },
      { name: "policy_number", label: "Номер поліса", type: "text", maxLength: 30 },
      {
        name: "blood_type",
        label: "Група крові",
        type: "enum",
        options: ["O+", "O-", "A+", "A-", "B+", "B-", "AB+", "AB-"],
      },
    ],
  },
  {
    path: "doctors",
    title: "Лікарі",
    recordTitle: personName,
    fields: [
      ...PERSON_FIELDS,
      { name: "specialty", label: "Спеціальність", type: "text", required: true, maxLength: 100 },
      { name: "department_id", label: "Відділення", type: "ref", ref: "departments" },
      PHONE,
      { name: "email", label: "Email", type: "email", maxLength: 100 },
      { name: "hire_date", label: "Дата прийому на роботу", type: "date", default: today },
    ],
  },
  {
    path: "departments",
    title: "Відділення",
    recordTitle: (record) => record.name,
    fields: [
      { name: "name", label: "Назва", type: "text", required: true, maxLength: 100 },
      { name: "floor", label: "Поверх", type: "integer", min: 0 },
      PHONE,
    ],
  },
  {
    path: "wards",
    title: "Палати",
    recordTitle: (record) => `№ ${record.number}`,
    fields: [
      { name: "number", label: "Номер", type: "text", required: true, maxLength: 10 },
      { name: "department_id", label: "Відділення", type: "ref", ref: "departments", required: true },
      {
        name: "type",
        label: "Тип",
        type: "enum",
        options: ["загальна", "одномісна", "інтенсивна терапія"],
        required: true,
        default: () => "загальна",
      },
      { name: "capacity", label: "Місткість", type: "integer", required: true, min: 1 },
    ],
  },
  {
    path: "diagnoses",
    title: "Діагнози",
    recordTitle: (record) => `${record.icd_code} — ${record.name}`,
    fields: [
      { name: "icd_code", label: "Код МКХ", type: "text", required: true, maxLength: 10 },
      { name: "name", label: "Назва", type: "text", required: true, maxLength: 200 },
    ],
  },
  {
    path: "medications",
    title: "Ліки",
    recordTitle: (record) => [record.name, record.dosage].filter(Boolean).join(" "),
    fields: [
      { name: "name", label: "Назва", type: "text", required: true, maxLength: 100 },
      { name: "dosage_form", label: "Форма", type: "text", required: true, maxLength: 50 },
      { name: "dosage", label: "Дозування", type: "text", maxLength: 50 },
      { name: "price", label: "Ціна", type: "decimal", min: 0 },
      { name: "stock_quantity", label: "Залишок", type: "integer", required: true, min: 0, default: () => 0 },
    ],
  },
  {
    path: "hospitalizations",
    title: "Госпіталізації",
    fields: [
      { name: "patient_id", label: "Пацієнт", type: "ref", ref: "patients", required: true },
      { name: "ward_id", label: "Палата", type: "ref", ref: "wards", required: true },
      { name: "attending_doctor_id", label: "Лікуючий лікар", type: "ref", ref: "doctors", required: true },
      { name: "diagnosis_id", label: "Діагноз", type: "ref", ref: "diagnoses" },
      { name: "admission_date", label: "Дата надходження", type: "date", required: true, default: today },
      { name: "discharge_date", label: "Дата виписки", type: "date" },
    ],
  },
  {
    path: "prescriptions",
    title: "Призначення",
    fields: [
      { name: "patient_id", label: "Пацієнт", type: "ref", ref: "patients", required: true },
      { name: "doctor_id", label: "Лікар", type: "ref", ref: "doctors", required: true },
      { name: "medication_id", label: "Ліки", type: "ref", ref: "medications", required: true },
      { name: "dose", label: "Доза", type: "text", required: true, maxLength: 50 },
      { name: "frequency", label: "Частота", type: "text", required: true, maxLength: 100 },
      { name: "start_date", label: "Початок", type: "date", required: true, default: today },
      { name: "end_date", label: "Закінчення", type: "date" },
    ],
  },
  {
    path: "appointments",
    title: "Записи на прийом",
    fields: [
      { name: "patient_id", label: "Пацієнт", type: "ref", ref: "patients", required: true },
      { name: "doctor_id", label: "Лікар", type: "ref", ref: "doctors", required: true },
      { name: "appointment_time", label: "Час прийому", type: "datetime", required: true },
      { name: "complaints", label: "Скарги", type: "textarea" },
      {
        name: "status",
        label: "Статус",
        type: "enum",
        options: ["заплановано", "завершено", "скасовано"],
        required: true,
        default: () => "заплановано",
      },
      { name: "created_at", label: "Створено", type: "datetime", readOnly: true },
    ],
  },
];

export const findResource = (path) => RESOURCES.find((resource) => resource.path === path);
