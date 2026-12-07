"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";

export default function Navbar() {
  const pathname = usePathname();

  const linkClass = (path: string) =>
    `transition hover:text-brand ${
      pathname === path ? "text-brand font-semibold" : "text-gray-700"
    }`;

  return (
    <nav className="flex items-center justify-between gap-3 bg-white px-4 py-4 shadow-sm sm:px-6">
      <Link
        href="/"
        className="shrink-0 text-xl font-bold tracking-tight sm:text-2xl"
      >
        MyBrand
      </Link>

      <div className="flex shrink-0 gap-3 text-sm sm:gap-6 sm:text-base md:text-lg">
        <Link href="/" className={linkClass("/")}>
          Home
        </Link>
        <Link href="/sales" className={linkClass("/sales")}>
          Sales
        </Link>
        <Link href="/about" className={linkClass("/about")}>
          About
        </Link>
        <Link href="/contact" className={linkClass("/contact")}>
          Contact
        </Link>
      </div>
    </nav>
  );
}
