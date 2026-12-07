import { NextResponse } from "next/server";

export async function GET() {
  const apiBaseUrl = process.env.PYTHON_API_URL;
  if (!apiBaseUrl) {
    return NextResponse.json(
      { error: "PYTHON_API_URL is not configured." },
      { status: 503 },
    );
  }

  const response = await fetch(new URL("/api/sales", apiBaseUrl), {
    cache: "no-store",
  });

  if (!response.ok) {
    return NextResponse.json(
      { error: "The sales API request failed." },
      { status: 502 },
    );
  }

  const sales: unknown = await response.json();
  if (!Array.isArray(sales)) {
    return NextResponse.json(
      { error: "The sales API returned an unexpected response." },
      { status: 502 },
    );
  }

  return NextResponse.json(sales, {
    headers: { "Cache-Control": "no-store" },
  });
}
