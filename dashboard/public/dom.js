// DOM construction. Text goes through textContent. href is set only after
// safeHttpUrl accepts it.

import { safeHttpUrl } from "./format.js";

export function el(doc, tag, className) {
  const node = doc.createElement(tag);
  if (className) node.className = className;
  return node;
}

export function svgEl(doc, tag, className) {
  const node = doc.createElementNS("http://www.w3.org/2000/svg", tag);
  if (className) node.setAttribute("class", className);
  return node;
}

export function setText(node, value) {
  node.textContent = value == null ? "" : String(value);
}

export function clear(node) {
  while (node.firstChild) node.removeChild(node.firstChild);
}

export function button(doc, className, label) {
  const node = el(doc, "button", className);
  node.type = "button";
  setText(node, label);
  return node;
}

export function appendLink(parent, doc, className, label, rawHref) {
  const href = safeHttpUrl(rawHref);
  if (href == null) {
    const span = el(doc, "span", className);
    setText(span, label == null || label === "" ? "unavailable link" : String(label));
    parent.appendChild(span);
    return span;
  }
  const link = el(doc, "a", className);
  setText(link, label == null || label === "" ? href : String(label));
  link.setAttribute("href", href);
  link.setAttribute("rel", "noreferrer noopener");
  link.setAttribute("target", "_blank");
  parent.appendChild(link);
  return link;
}
