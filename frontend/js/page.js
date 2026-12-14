import { api } from "./api.js";
import { el } from "./dom.js";
import { openRecordForm } from "./form.js";
import { loadLookups } from "./lookups.js";

const PAGE_SIZE = 20;

/** One table: a paginated list with create, edit and delete. */
export class ResourcePage {
  #resource;
  #root;
  #offset = 0;
  #lookups = new Map();

  constructor(resource, root) {
    this.#resource = resource;
    this.#root = root;
  }

  async show() {
    this.#root.replaceChildren(el("p", { className: "muted" }, "Завантаження…"));
    try {
      const [page, lookups] = await Promise.all([
        api.list(this.#resource.path, { limit: PAGE_SIZE, offset: this.#offset }),
        loadLookups(this.#resource.fields),
      ]);
      if (page.items.length === 0 && this.#offset > 0) {
        this.#offset = Math.max(0, this.#offset - PAGE_SIZE);
        return this.show();
      }
      this.#lookups = lookups;
      this.#render(page);
    } catch (error) {
      this.#root.replaceChildren(el("div", { className: "notice" }, error.message));
    }
  }

  #render(page) {
    const { title, fields } = this.#resource;
    this.#root.replaceChildren(
      el(
        "header",
        { className: "page-header" },
        el("h1", {}, title),
        el("span", { className: "muted" }, `Записів: ${page.total}`),
        el("button", { className: "primary", onClick: () => this.#openForm() }, "+ Додати"),
      ),
      el("div", { className: "notice", hidden: true }),
      el(
        "div",
        { className: "table-wrap" },
        el(
          "table",
          {},
          el("thead", {}, el("tr", {}, el("th", {}, "ID"), fields.map((field) => el("th", {}, field.label)), el("th"))),
          el(
            "tbody",
            {},
            page.items.length === 0
              ? el("tr", {}, el("td", { colspan: fields.length + 2, className: "muted" }, "Записів немає"))
              : page.items.map((record) => this.#row(record)),
          ),
        ),
      ),
      this.#pager(page),
    );
  }

  #row(record) {
    return el(
      "tr",
      {},
      el("td", { className: "muted" }, record.id),
      this.#resource.fields.map((field) => el("td", {}, formatValue(field, record[field.name], this.#lookups))),
      el(
        "td",
        { className: "row-actions" },
        el("button", { onClick: () => this.#openForm(record) }, "Редагувати"),
        el("button", { className: "danger", onClick: () => this.#delete(record) }, "Видалити"),
      ),
    );
  }

  #pager({ total, items }) {
    const first = total === 0 ? 0 : this.#offset + 1;
    const last = this.#offset + items.length;
    return el(
      "footer",
      { className: "pager" },
      el("button", { disabled: this.#offset === 0, onClick: () => this.#goTo(this.#offset - PAGE_SIZE) }, "← Назад"),
      el("span", { className: "muted" }, `${first}–${last} з ${total}`),
      el("button", { disabled: last >= total, onClick: () => this.#goTo(this.#offset + PAGE_SIZE) }, "Далі →"),
    );
  }

  #goTo(offset) {
    this.#offset = Math.max(0, offset);
    this.show();
  }

  async #openForm(record) {
    const { path } = this.#resource;
    const saved = await openRecordForm({
      resource: this.#resource,
      record,
      lookups: this.#lookups,
      save: (values) => (record ? api.update(path, record.id, values) : api.create(path, values)),
    });
    if (saved) await this.show();
  }

  async #delete(record) {
    if (!confirm(`Видалити запис #${record.id}?`)) return;
    try {
      await api.remove(this.#resource.path, record.id);
      await this.show();
    } catch (error) {
      const notice = this.#root.querySelector(".notice");
      notice.textContent = error.message;
      notice.hidden = false;
    }
  }
}

function formatValue(field, value, lookups) {
  if (value === null || value === undefined || value === "") return "—";
  switch (field.type) {
    case "ref":
      return lookups.get(field.ref).get(value) ?? `#${value}`;
    case "date":
      return value.split("-").reverse().join(".");
    case "datetime": {
      const [date, time] = value.split("T");
      return `${date.split("-").reverse().join(".")} ${time.slice(0, 5)}`;
    }
    default:
      return String(value);
  }
}
