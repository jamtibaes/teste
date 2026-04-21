import { ReactNode } from "react";
import styles from "./Card.module.css";

type Props = {
  children: ReactNode;
  className?: string;
  onClick?: () => void;
  clickable?: boolean;
};

export default function Card({ children, className = "", onClick, clickable }: Props) {
  return (
    <div
      className={`${styles.card} ${clickable ? styles.clickable : ""} ${className}`}
      onClick={onClick}
    >
      {children}
    </div>
  );
}
