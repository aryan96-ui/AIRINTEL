import { type LucideIcon } from "lucide-react";
import { clsx } from "clsx";
import { twMerge } from "tailwind-merge";

interface StatCardProps {
  title: string;
  value: string | number;
  change?: number;
  icon: LucideIcon;
  description?: string;
}

export default function StatCard({
  title,
  value,
  change,
  icon: Icon,
  description,
}: StatCardProps) {
  return (
    <div className="bg-white rounded-xl border border-gray-200 p-6 shadow-sm">
      <div className="flex items-center justify-between">
        <div>
          <p className="text-sm font-medium text-gray-500">{title}</p>
          <p className="text-2xl font-bold text-gray-900 mt-1">{value}</p>
          {change !== undefined && (
            <p
              className={twMerge(
                "text-sm font-medium mt-1",
                clsx(
                  change > 0 ? "text-red-600" : "text-green-600",
                  "flex items-center gap-1"
                )
              )}
            >
              {change > 0 ? "↑" : "↓"} {Math.abs(change).toFixed(2)}%
            </p>
          )}
          {description && (
            <p className="text-xs text-gray-400 mt-1">{description}</p>
          )}
        </div>
        <div className="w-12 h-12 bg-airintel-50 rounded-lg flex items-center justify-center">
          <Icon className="w-6 h-6 text-airintel-600" />
        </div>
      </div>
    </div>
  );
}
