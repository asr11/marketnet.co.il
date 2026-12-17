(function(wp){
  var el = wp.element.createElement;
  var InspectorControls = wp.blockEditor.InspectorControls;
  var PanelBody = wp.components.PanelBody;
  var TextControl = wp.components.TextControl;
  wp.blocks.registerBlockType('mn/quote-modal', {
    edit: function(props){
      return el(wp.element.Fragment, {},
        el(InspectorControls, {},
          el(PanelBody, { title: 'הגדרות מודאל' },
            el(TextControl, { label: 'כותרת חלון', value: props.attributes.title || '', onChange: function(v){ props.setAttributes({ title: v }); } })
          )
        ),
        el('div', { className: 'mn-editor-box' }, 'מודאל הצעת מחיר מהירה (<dialog>) — ' + (props.attributes.title || 'מרקט נט'))
      );
    },
    save: function(){ return null; }
  });
})(window.wp);
