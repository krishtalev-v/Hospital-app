import { api } from "./api.js";
import { findResource } from "./resources.js";

/** The API's maximum page size; references beyond it are shown by id. */
const LOOKUP_LIMIT = 100;

/** For each resource referenced by `fields`: a Map of record id → display title. */
export async function loadLookups(fields) {
  const paths = [...new Set(fields.filter((field) => field.type === "ref").map((field) => field.ref))];
  const entries = await Promise.all(
    paths.map(async (path) => {
      const page = await api.list(path, { limit: LOOKUP_LIMIT, offset: 0 });
      const { recordTitle } = findResource(path);
      return [path, new Map(page.items.map((record) => [record.id, recordTitle(record)]))];
    }),
  );
  return new Map(entries);
}
