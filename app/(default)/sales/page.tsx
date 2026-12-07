"use client";

import { useEffect, useState } from "react";

type Sale = Record<string, unknown>;

const pageSize = 50;

function isSaleArray(value: unknown): value is Sale[] {
  return (
    Array.isArray(value) &&
    value.every(
      (record) =>
        typeof record === "object" && record !== null && !Array.isArray(record),
    )
  );
}

function formatValue(value: unknown): string {
  if (value === null || value === undefined) {
    return "—";
  }

  return typeof value === "object" ? JSON.stringify(value) : String(value);
}

export default function SalesPage() {
  const [sales, setSales] = useState<Sale[]>([]);
  const [error, setError] = useState<string | null>(null);
  const [isLoading, setIsLoading] = useState(true);
  const [page, setPage] = useState(0);

  useEffect(() => {
    let isCurrent = true;

    async function loadSales() {
      try {
        const response = await fetch("/api/sales");
        if (!response.ok) {
          throw new Error("Unable to load sales. Please try again later.");
        }

        const result: unknown = await response.json();
        if (!isSaleArray(result)) {
          throw new Error("The sales API returned an unexpected response.");
        }

        if (isCurrent) {
          setSales(result);
        }
      } catch (loadError) {
        if (isCurrent) {
          setError(
            loadError instanceof Error
              ? loadError.message
              : "Unable to load sales. Please try again later.",
          );
        }
      } finally {
        if (isCurrent) {
          setIsLoading(false);
        }
      }
    }

    void loadSales();
    return () => {
      isCurrent = false;
    };
  }, []);

  const columns = Array.from(
    new Set(sales.flatMap((sale) => Object.keys(sale))),
  );
  const pageCount = Math.ceil(sales.length / pageSize);
  const visibleSales = sales.slice(page * pageSize, (page + 1) * pageSize);

  return (
    <section className="grow bg-gray-50 px-4 py-12 sm:px-6 lg:px-8">
      <div className="mx-auto max-w-7xl">
        <div className="mb-8">
          <h1 className="text-3xl font-semibold text-gray-900">Sales</h1>
          <p className="mt-2 text-gray-600">
            Sales records loaded from the API.
          </p>
        </div>

        <div className="overflow-hidden rounded-lg border border-gray-200 bg-white shadow-sm">
          {isLoading ? (
            <p className="p-6 text-sm text-gray-600" role="status">
              Loading sales…
            </p>
          ) : error ? (
            <p className="p-6 text-sm text-red-700" role="alert">
              {error}
            </p>
          ) : sales.length === 0 ? (
            <p className="p-6 text-sm text-gray-600">No sales found.</p>
          ) : (
            <>
              <div className="border-b border-gray-200 px-6 py-4 text-sm text-gray-600">
                {sales.length.toLocaleString()} records
              </div>
              <div className="overflow-x-auto">
                <table className="w-full text-left text-sm">
                  <thead className="bg-gray-50 text-xs uppercase text-gray-500">
                    <tr>
                      {columns.map((column) => (
                        <th className="px-6 py-3 font-medium" key={column}>
                          {column.replaceAll("_", " ")}
                        </th>
                      ))}
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-gray-100 text-gray-700">
                    {visibleSales.map((sale, index) => (
                      <tr
                        key={String(sale.event_id ?? page * pageSize + index)}
                      >
                        {columns.map((column) => (
                          <td
                            className="whitespace-nowrap px-6 py-4"
                            key={column}
                          >
                            {formatValue(sale[column])}
                          </td>
                        ))}
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
              <div className="flex items-center justify-between border-t border-gray-200 px-6 py-4 text-sm text-gray-600">
                <span>
                  Page {page + 1} of {pageCount}
                </span>
                <div className="flex gap-2">
                  <button
                    className="rounded border border-gray-300 px-3 py-1.5 disabled:cursor-not-allowed disabled:opacity-50"
                    disabled={page === 0}
                    onClick={() => setPage((currentPage) => currentPage - 1)}
                    type="button"
                  >
                    Previous
                  </button>
                  <button
                    className="rounded border border-gray-300 px-3 py-1.5 disabled:cursor-not-allowed disabled:opacity-50"
                    disabled={page + 1 >= pageCount}
                    onClick={() => setPage((currentPage) => currentPage + 1)}
                    type="button"
                  >
                    Next
                  </button>
                </div>
              </div>
            </>
          )}
        </div>
      </div>
    </section>
  );
}
