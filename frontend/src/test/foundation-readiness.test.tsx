import { render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { useForm } from "react-hook-form";
import { afterEach, describe, expect, it, vi } from "vitest";

import { Button } from "@/components/ui/button";
import { applyFieldErrorMessages } from "@/lib/forms";
import { HttpTransportError, requestJson } from "@/lib/http";
import { cn } from "@/lib/utils";

type SampleFields = {
  sampleField: string;
};

function HookFormHarness() {
  const {
    register,
    handleSubmit,
    setError,
    formState: { errors },
  } = useForm<SampleFields>({
    defaultValues: { sampleField: "" },
  });

  const onSubmit = (values: SampleFields) => {
    if (!values.sampleField.trim()) {
      applyFieldErrorMessages<SampleFields>(
        { sampleField: "Sample required message" },
        setError,
      );
    }
  };

  return (
    <form onSubmit={handleSubmit(onSubmit)}>
      <label htmlFor="sample-input">Sample</label>
      <input id="sample-input" {...register("sampleField")} />
      {errors.sampleField ? (
        <span role="alert">{errors.sampleField.message}</span>
      ) : null}
      <Button type="submit">Validate</Button>
    </form>
  );
}

describe("P2-04 Toolchain & Utilities Readiness", () => {
  afterEach(() => {
    vi.restoreAllMocks();
  });

  it("merges Tailwind classes cleanly via cn()", () => {
    expect(cn("px-2 py-1", "px-4")).toBe("py-1 px-4");
  });

  it("supports React Hook Form registration and server-error mapping helper", async () => {
    const user = userEvent.setup();
    render(<HookFormHarness />);

    await user.click(screen.getByRole("button", { name: /validate/i }));

    await waitFor(() => {
      expect(screen.getByRole("alert")).toHaveTextContent("Sample required message");
    });
  });

  it("performs JSON requests and rejects non-ok responses via Native Fetch", async () => {
    const okFetch = vi.fn<typeof globalThis.fetch>().mockResolvedValue(
      new Response(JSON.stringify({ ready: true }), {
        status: 200,
        headers: { "Content-Type": "application/json" },
      }),
    );
    vi.stubGlobal("fetch", okFetch);

    const payload = await requestJson<{ ready: boolean }>("/__foundation-check__");
    expect(payload).toEqual({ ready: true });
    expect(okFetch).toHaveBeenCalledTimes(1);

    const failFetch = vi.fn<typeof globalThis.fetch>().mockResolvedValue(
      new Response(JSON.stringify({ detail: "Unavailable" }), {
        status: 503,
        statusText: "Service Unavailable",
      }),
    );
    vi.stubGlobal("fetch", failFetch);

    await expect(
      requestJson("/__foundation-check__"),
    ).rejects.toMatchObject({
      name: "HttpTransportError",
      status: 503,
      body: { detail: "Unavailable" },
    } satisfies Partial<HttpTransportError>);

    const emptyFetch = vi
      .fn<typeof globalThis.fetch>()
      .mockResolvedValue(new Response(null, { status: 204 }));
    vi.stubGlobal("fetch", emptyFetch);
    await expect(requestJson<null>("/__foundation-check__")).resolves.toBeNull();

    const textErrFetch = vi.fn<typeof globalThis.fetch>().mockResolvedValue(
      new Response("Bad Gateway", { status: 502, statusText: "Bad Gateway" }),
    );
    vi.stubGlobal("fetch", textErrFetch);
    await expect(requestJson("/__foundation-check__")).rejects.toMatchObject({
      name: "HttpTransportError",
      status: 502,
      body: "Bad Gateway",
    } satisfies Partial<HttpTransportError>);
  });
});
