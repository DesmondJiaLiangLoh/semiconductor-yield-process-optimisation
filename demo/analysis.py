from pathlib import Path
import json
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans
from scipy.cluster.hierarchy import linkage, fcluster
from scipy.stats import f_oneway
import statsmodels.api as sm

def analyse():
    rng=np.random.default_rng(2010)
    latent=rng.normal(size=(31,4)); defects=np.maximum(0,100+20*latent@rng.normal(size=(4,12))+rng.normal(0,8,(31,12)))
    x=StandardScaler().fit_transform(defects); p=PCA(n_components=4); scores=p.fit_transform(x)
    ward=fcluster(linkage(scores,method='ward'),4,criterion='maxclust'); km=KMeans(n_clusters=4,n_init=20,random_state=2010).fit_predict(scores)
    params=rng.normal(size=(71,10)); y=95+params@np.array([.1,-.8,.3,0,0,0,0,0,0,0])+rng.normal(0,1,71); model=sm.OLS(y,sm.add_constant(params)).fit()
    groups=[rng.normal(mu,3,16) for mu in [40,45,43]]; f,pval=f_oneway(*groups)
    sample=groups[1]; mean=sample.mean(); sd=sample.std(ddof=1); lsl,usl=30,60
    return dict(variance=p.explained_variance_ratio_.tolist(),scores=scores[:,:2].tolist(),ward=ward.tolist(),clusters=km.tolist(),r2=float(model.rsquared),coefficients=model.params.tolist(),residuals=model.resid.tolist(),fitted=model.fittedvalues.tolist(),experiment=[g.tolist() for g in groups],means=[float(g.mean()) for g in groups],anova_f=float(f),anova_p=float(pval),cp=float((usl-lsl)/(6*sd)),cpk=float(min(usl-mean,mean-lsl)/(3*sd)))
if __name__=='__main__':
    out=Path(__file__).resolve().parents[1]/'results.json'; out.write_text(json.dumps(analyse(),indent=2)); print(out)
