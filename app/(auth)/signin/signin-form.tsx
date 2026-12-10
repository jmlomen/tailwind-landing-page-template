"use client";

import type { FormEvent, ReactNode } from "react";

type SignInFormProps = {
  children: ReactNode;
};

export default function SignInForm({ children }: SignInFormProps) {
  const handleSubmit = (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    console.log("Sign-in form submitted");
  };

  return <form onSubmit={handleSubmit}>{children}</form>;
}
