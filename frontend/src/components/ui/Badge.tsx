import styles from "./Badge.module.css";

type Color = "orange" | "green" | "red" | "blue" | "gray" | "yellow";

const statusMap: Record<string, Color> = {
  estoque: "green",
  demonstracao: "blue",
  contrato: "orange",
  locacao: "orange",
  manutencao: "red",
  reservado: "yellow",
  backup: "gray",
  baixado: "gray",
  ativo: "green",
  encerrado: "gray",
  suspenso: "red",
  a_vencer: "yellow",
  ok: "green",
  danificado: "red",
  faltando: "yellow",
};

type Props = { label: string; color?: Color };

export default function Badge({ label, color }: Props) {
  const c = color ?? statusMap[label] ?? "gray";
  return <span className={`${styles.badge} ${styles[c]}`}>{label.replace(/_/g, " ")}</span>;
}
