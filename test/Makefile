harmony-image: Dockerfile harmony/environment.yaml
	docker build -t ghcr.io/nasa/regression-tests-harmony:latest -f ./Dockerfile \
	--build-arg notebook=Harmony.ipynb --build-arg sub_dir=harmony .

harmony-regression-image: Dockerfile harmony-regression/environment.yaml
	docker build -t ghcr.io/nasa/regression-tests-harmony-regression:latest -f ./Dockerfile \
	--build-arg notebook=HarmonyRegression.ipynb --build-arg sub_dir=harmony-regression .

hga-image: pip.Dockerfile hga/requirements.txt
	docker build -t ghcr.io/nasa/regression-tests-hga:latest -f ./pip.Dockerfile \
	--build-arg notebook=HGA_Regression.ipynb --build-arg sub_dir=hga \
	--build-arg shared_utils=true .

hoss-image: Dockerfile hoss/environment.yaml
	docker build -t ghcr.io/nasa/regression-tests-hoss:latest -f ./Dockerfile \
	--build-arg notebook=HOSS_Regression.ipynb --build-arg sub_dir=hoss \
	--build-arg shared_utils=true .

hybig-image: Dockerfile hybig/environment.yaml
	docker build -t ghcr.io/nasa/regression-tests-hybig:latest -f ./Dockerfile \
	--build-arg notebook=HyBIG_Regression.ipynb --build-arg sub_dir=hybig .

imagenator-image: Dockerfile imagenator/environment.yaml
	docker build -t ghcr.io/nasa/regression-tests-imagenator:latest -f ./Dockerfile \
	--build-arg notebook=imagenator_Regression.ipynb --build-arg sub_dir=imagenator \
	--build-arg shared_utils=true .

nsidc-icesat2-image: Dockerfile nsidc-icesat2/environment.yaml
	docker build -t ghcr.io/nasa/regression-tests-nsidc-icesat2:latest -f ./Dockerfile \
	--build-arg notebook=NSIDC-ICESAT2_Regression.ipynb --build-arg sub_dir=nsidc-icesat2 \
	--build-arg shared_utils=true .

nsidc-smap-image: Dockerfile nsidc-smap/environment.yaml
	docker build -t ghcr.io/nasa/regression-tests-nsidc-smap:latest -f ./Dockerfile \
	--build-arg notebook=nsidc-smap_Regression.ipynb --build-arg sub_dir=nsidc-smap \
	--build-arg shared_utils=true .

regridder-image: Dockerfile regridder/environment.yaml
	docker build -t ghcr.io/nasa/regression-tests-regridder:latest -f ./Dockerfile \
	--build-arg notebook=Regridder_Regression.ipynb --build-arg sub_dir=regridder \
	--build-arg shared_utils=true .

smap-l2-gridder-image: pip.Dockerfile smap-l2-gridder/requirements.txt
	docker build -t ghcr.io/nasa/regression-tests-smap-l2-gridder:latest -f ./pip.Dockerfile \
	--build-arg notebook=smap-l2-gridder_Regression.ipynb --build-arg sub_dir=smap-l2-gridder \
	--build-arg shared_utils=true .

swath-projector-image: Dockerfile swath-projector/environment.yaml
	docker build -t ghcr.io/nasa/regression-tests-swath-projector:latest -f ./Dockerfile \
	--build-arg notebook=SwathProjector_Regression.ipynb --build-arg sub_dir=swath-projector \
	--build-arg shared_utils=true .

satellite-in-situ-matchup-image: pip.Dockerfile satellite-in-situ-matchup/requirements.txt
	docker build -t ghcr.io/nasa/regression-tests-satellite-in-situ-matchup:latest -f ./pip.Dockerfile \
	--build-arg notebook=satellite-in-situ-matchup_Regression.ipynb --build-arg sub_dir=satellite-in-situ-matchup \
	--build-arg shared_utils=true .

subset-band-name-image: Dockerfile subset-band-name/environment.yaml
	docker build -t ghcr.io/nasa/regression-tests-subset-band-name:latest -f ./Dockerfile \
	--build-arg notebook=SubsetBandName_Regression.ipynb --build-arg sub_dir=subset-band-name \
	--build-arg shared_utils=true .

trajectory-subsetter-image: Dockerfile trajectory-subsetter/environment.yaml
	docker build -t ghcr.io/nasa/regression-tests-trajectory-subsetter:latest -f ./Dockerfile \
	--build-arg notebook=TrajectorySubsetter_Regression.ipynb --build-arg sub_dir=trajectory-subsetter \
	--build-arg shared_utils=true .

variable-subsetter-image: Dockerfile variable-subsetter/environment.yaml
	docker build -t ghcr.io/nasa/regression-tests-variable-subsetter:latest -f ./Dockerfile \
	--build-arg notebook=VariableSubsetter_Regression.ipynb --build-arg sub_dir=variable-subsetter .

geoloco-image: Dockerfile geoloco/environment.yaml
	docker build -t ghcr.io/nasa/regression-tests-geoloco:latest -f ./Dockerfile \
	--build-arg notebook=Geoloco_Regression.ipynb --build-arg sub_dir=geoloco .

giovanni-averaging-service-image: Dockerfile giovanni-averaging-service/environment.yaml
	docker build -t ghcr.io/nasa/regression-tests-giovanni-averaging-service:latest -f ./Dockerfile \
	--build-arg notebook=GiovanniAveragingService_Regression.ipynb --build-arg sub_dir=giovanni-averaging-service .

giovanni-time-series-adapter-image: Dockerfile giovanni-time-series-adapter/environment.yaml
	docker build -t ghcr.io/nasa/regression-tests-giovanni-time-series-adapter:latest -f ./Dockerfile \
	--build-arg notebook=GiovanniTimeSeriesAdapter_Regression.ipynb --build-arg sub_dir=giovanni-time-series-adapter .

net2cog-image: Dockerfile net2cog/environment.yaml
	docker build -t ghcr.io/nasa/regression-tests-net2cog:latest -f ./Dockerfile \
	--build-arg notebook=net2cog_Regression.ipynb --build-arg sub_dir=net2cog \
	--build-arg shared_utils=true .

sambah-image: Dockerfile sambah/environment.yaml
	docker build -t ghcr.io/nasa/regression-tests-sambah:latest -f ./Dockerfile \
	--build-arg notebook=SAMBAH_Regression.ipynb --build-arg sub_dir=sambah \
	--build-arg shared_utils=true .

opera-rtc-s1-browse-image: Dockerfile opera-rtc-s1-browse/environment.yaml
	docker build -t ghcr.io/nasa/regression-tests-opera-rtc-s1-browse:latest -f ./Dockerfile \
	--build-arg notebook=opera-rtc-s1-browse_Regression.ipynb --build-arg sub_dir=opera-rtc-s1-browse .

nisar-py-image: Dockerfile nisar-py/environment.yaml
	docker build -t ghcr.io/nasa/regression-tests-nisar-py:latest -f ./Dockerfile \
	--build-arg notebook=nisar-py_Regression.ipynb --build-arg sub_dir=nisar-py \
	--build-arg shared_utils=true .

casper-image: Dockerfile casper/environment.yaml
	docker build -t ghcr.io/nasa/regression-tests-casper:latest -f ./Dockerfile \
	--build-arg notebook=CASPER_Regression.ipynb --build-arg sub_dir=casper \
	--build-arg shared_utils=true .

podaac-l2-subsetter-image: Dockerfile podaac-l2-subsetter/environment.yaml
	docker build -t ghcr.io/nasa/regression-tests-podaac-l2-subsetter:latest -f ./Dockerfile \
	--build-arg notebook=podaac-l2-subsetter_Regression.ipynb --build-arg sub_dir=podaac-l2-subsetter \
	--build-arg shared_utils=true .

harmony-flow-image: Dockerfile harmony-flow/environment.yaml
	docker build -t ghcr.io/nasa/regression-tests-harmony-flow:latest -f ./Dockerfile \
	--build-arg notebook=harmony-flow_Regression.ipynb --build-arg sub_dir=harmony-flow .

compositor-image: pip.Dockerfile compositor/requirements.txt
	docker build -t ghcr.io/nasa/regression-tests-compositor:latest -f ./pip.Dockerfile \
	--build-arg notebook=Compositor_Regression.ipynb --build-arg sub_dir=compositor .

images: harmony-image \
	harmony-regression-image \
	hga-image \
	hoss-image \
	hybig-image \
	imagenator-image \
	nsidc-icesat2-image \
	nsidc-smap-image \
	regridder-image \
	satellite-in-situ-matchup-image \
	smap-l2-gridder-image \
	subset-band-name-image \
	swath-projector-image \
	trajectory-subsetter-image \
	variable-subsetter-image \
	geoloco-image \
	giovanni-averaging-service-image \
	giovanni-time-series-adapter-image \
	net2cog-image \
	sambah-image \
	opera-rtc-s1-browse-image \
	nisar-py-image \
	casper-image \
	podaac-l2-subsetter-image \
	harmony-flow-image \
	compositor-image
