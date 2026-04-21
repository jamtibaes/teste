import { ReactNode } from "react";
import styles from "./Table.module.css";

type Column<T> = {
  header: string;
  accessor: keyof T | ((row: T) => ReactNode);
  width?: string;
};

type Props<T> = {
  columns: Column<T>[];
  data: T[];
  keyField: keyof T;
  loading?: boolean;
  emptyMessage?: string;
};

export default function Table<T>({ columns, data, keyField, loading, emptyMessage = "Nenhum registro encontrado" }: Props<T>) {
  return (
    <div className={styles.wrapper}>
      <table className={styles.table}>
        <thead>
          <tr>
            {columns.map((col) => (
              <th key={String(col.header)} style={{ width: col.width }}>{col.header}</th>
            ))}
          </tr>
        </thead>
        <tbody>
          {loading ? (
            <tr><td colSpan={columns.length} className={styles.empty}>Carregando...</td></tr>
          ) : data.length === 0 ? (
            <tr><td colSpan={columns.length} className={styles.empty}>{emptyMessage}</td></tr>
          ) : (
            data.map((row) => (
              <tr key={String(row[keyField])}>
                {columns.map((col) => (
                  <td key={String(col.header)}>
                    {typeof col.accessor === "function" ? col.accessor(row) : String(row[col.accessor] ?? "")}
                  </td>
                ))}
              </tr>
            ))
          )}
        </tbody>
      </table>
    </div>
  );
}
