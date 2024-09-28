
import React, { Component} from "react";

class ImageComponent extends Component {
    render() {
      const { src, width, height } = this.props;
      var imgStyle = {
        width: '100%',
        height: '100%',
        objectFit: 'cover',
      };

      if(this.props.ifRadius){
        imgStyle = {
          width: '100%',
          height: '100%',
          objectFit: 'cover',
          borderRadius:15,
        };
      }
 
      


      const divStyle = {
        width: width,
        height: height,
        overflow: 'hidden',
        display: 'flex',
        justifyContent: 'center',
        alignItems: 'center'
      };

      return (
        <div style={divStyle}>
          {src == undefined ?(""):(
            <img src={src} alt="img" style={imgStyle}/>
          )}
          
        </div>
      );
    }
  }
  
  export default ImageComponent;