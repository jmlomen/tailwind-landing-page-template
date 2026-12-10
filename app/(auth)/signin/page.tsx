import Link from "next/link";
import GitHubSignInButton from "@/components/github-sign-in-button";
import type { Metadata } from "next";

export const metadata: Metadata = {
  title: "Sign In - Simple",
  description: "Page description",
};

export default function SignIn() {
  return (
    <div>
      <div className="mb-10">
        <h1 className="text-4xl font-bold">Sign in to your account</h1>
      </div>
      <GitHubSignInButton className="btn w-full cursor-pointer bg-linear-to-t from-gray-900 to-gray-700 bg-size-[100%_100%] bg-bottom text-white shadow-sm hover:bg-size-[100%_150%]">
        Continue with GitHub
      </GitHubSignInButton>
      <div className="mt-6 text-center">
        <Link
          className="text-sm text-gray-700 underline hover:no-underline"
          href="/reset-password"
        >
          Forgot password
        </Link>
      </div>
    </div>
  );
}
