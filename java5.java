public int primeraVentanaObjetivo(int longitud, double objetivo) {
	int res = -1;
	for (int i = 0; i < coches.size() - longitud + 1; i++) {
		double suma = 0;
		for (int j = i; j < longitud + i; j++) {
			suma += coches.get(i + j).getCosteReparacion();
		}
		if (suma >= objetivo) {
			res = i;
			break;
		}
	}
	return res;
}
