const API_BASE = "/api/v1";

export class ApiError extends Error {
  constructor(status, body) {
    super(typeof body?.detail === "string" ? body.detail : `Помилка ${status}`);
    this.status = status;
    this.body = body;
  }

  /** Field-level problems from a 422 response: [{ field, message }]. */
  get fieldErrors() {
    const detail = this.body?.detail;
    if (!Array.isArray(detail)) return [];
    return detail.map((item) => ({ field: item.loc.at(-1), message: item.msg }));
  }
}

async function request(method, path, body) {
  const response = await fetch(`${API_BASE}${path}`, {
    method,
    headers: body === undefined ? undefined : { "Content-Type": "application/json" },
    body: body === undefined ? undefined : JSON.stringify(body),
  });
  if (response.status === 204) return null;

  const data = await response.json().catch(() => null);
  if (!response.ok) throw new ApiError(response.status, data);
  return data;
}

export const api = {
  list: (path, { limit, offset }) => request("GET", `/${path}?limit=${limit}&offset=${offset}`),
  create: (path, values) => request("POST", `/${path}`, values),
  update: (path, id, values) => request("PATCH", `/${path}/${id}`, values),
  remove: (path, id) => request("DELETE", `/${path}/${id}`),
};
