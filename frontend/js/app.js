import { el } from "./dom.js";
import { ResourcePage } from "./page.js";
import { RESOURCES, findResource } from "./resources.js";

const nav = document.querySelector("#nav");
const main = document.querySelector("#main");

/** The table named in the URL hash (#/patients), or the first one. */
const currentResource = () => findResource(location.hash.slice(2)) ?? RESOURCES[0];

function route() {
  const resource = currentResource();
  document.title = `${resource.title} — Лікарня`;
  nav.replaceChildren(
    ...RESOURCES.map((item) =>
      el("a", { href: `#/${item.path}`, "aria-current": item === resource ? "page" : undefined }, item.title),
    ),
  );
  // A fresh container per navigation: a page still loading for the previous table renders into a detached node.
  const container = el("section");
  main.replaceChildren(container);
  new ResourcePage(resource, container).show();
}

window.addEventListener("hashchange", route);
route();
