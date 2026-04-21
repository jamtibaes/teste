import { InputHTMLAttributes, forwardRef } from "react";
import styles from "./Input.module.css";

type Props = InputHTMLAttributes<HTMLInputElement> & {
  label?: string;
  error?: string;
};

const Input = forwardRef<HTMLInputElement, Props>(({ label, error, className = "", ...rest }, ref) => (
  <div className={styles.field}>
    {label && <label className={styles.label}>{label}</label>}
    <input ref={ref} className={`${styles.input} ${error ? styles.err : ""} ${className}`} {...rest} />
    {error && <span className={styles.errorMsg}>{error}</span>}
  </div>
));

Input.displayName = "Input";
export default Input;
