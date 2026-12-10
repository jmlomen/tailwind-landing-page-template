"use client";

import { signIn } from "next-auth/react";
import type { ButtonHTMLAttributes, ReactNode } from "react";

type GitHubSignInButtonProps = ButtonHTMLAttributes<HTMLButtonElement> & {
  children: ReactNode;
};

export default function GitHubSignInButton({
  children,
  onClick,
  ...props
}: GitHubSignInButtonProps) {
  return (
    <button
      {...props}
      type="button"
      onClick={(event) => {
        onClick?.(event);
        if (!event.defaultPrevented) {
          void signIn("github", { callbackUrl: "/" });
        }
      }}
    >
      {children}
    </button>
  );
}
