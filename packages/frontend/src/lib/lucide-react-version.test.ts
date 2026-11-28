import { describe, expect, it } from "vitest";

import * as icons from "lucide-react";

// Icons added in lucide-react 1.83.0. They are not imported by the app yet, so
// this test exists to prove the dependency actually moved past 1.63.0 and that
// the packages resolve the new icon set.
const iconsAddedIn1830 = [
  "Balcony",
  "BoxingGlove",
  "ChevronsDownUpOffset",
  "ChevronsRightLeftOffset",
  "MailSend",
] as const;

describe("lucide-react 1.83.0 icon set", () => {
  it("exports the icons added in 1.83.0", () => {
    const missing = iconsAddedIn1830.filter((name) => icons[name] === undefined);
    expect(missing).toEqual([]);
  });
});
